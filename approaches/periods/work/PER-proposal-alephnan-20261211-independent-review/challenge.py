"""Independent challenge computations for the five priority proofs.

Reviewer-written controls for ENC-0001, DET-0001, PR #46 Theorem 1, the PR #59
transfer (with the pointwise complex form used downstream by PR #71) and the
PR #55 all-index criterion.  Nothing here is imported from the
reviewed packages except ``shared.catalan`` (the object under review in ENC-0001).
Rational identities are exact; floating-point lines are printed to few digits
and are labelled as numerical illustrations.

    python -B approaches/periods/work/PER-proposal-alephnan-20261211-independent-review/challenge.py --check
"""

from __future__ import annotations

import argparse
import cmath
import math
import pathlib
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure as shared_enclosure  # noqa: E402
from shared.catalan import polynomial_interval as shared_polynomial_interval  # noqa: E402

OUT: list[str] = []


def say(text: str = "") -> None:
    OUT.append(text)


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def sig(x: float, digits: int = 6) -> str:
    return f"{x:.{digits}g}"


# --------------------------------------------------------------------------
# Shared exact helpers
# --------------------------------------------------------------------------

def v2(q: Fr) -> int:
    """2-adic valuation of a nonzero rational."""
    num, den, val = abs(q.numerator), q.denominator, 0
    while num % 2 == 0:
        num //= 2
        val += 1
    while den % 2 == 0:
        den //= 2
        val -= 1
    return val


def odd_part(n: int) -> int:
    while n % 2 == 0:
        n //= 2
    return n


def series_mul(a: list[Fr], b: list[Fr], size: int) -> list[Fr]:
    out = [Fr(0)] * size
    for i, x in enumerate(a[:size]):
        if x:
            for j, y in enumerate(b[: size - i]):
                if y:
                    out[i + j] += x * y
    return out


def interval_mul(a, b):
    products = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return min(products), max(products)


def poly_interval(coefficients: list[Fr], bounds) -> tuple[Fr, Fr]:
    """Interval Horner written independently of shared.catalan."""
    low = high = Fr(coefficients[-1])
    for c in reversed(coefficients[:-1]):
        low, high = interval_mul((low, high), bounds)
        low, high = low + c, high + c
    return low, high


def solve(matrix: list[list[Fr]], rhs: list[Fr]) -> list[Fr]:
    """Exact Gauss-Jordan solution of a nonsingular square system."""
    n = len(matrix)
    aug = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next(r for r in range(col, n) if aug[r][col] != 0)
        aug[col], aug[pivot] = aug[pivot], aug[col]
        inv = 1 / aug[col][col]
        aug[col] = [x * inv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                factor = aug[r][col]
                aug[r] = [x - factor * y for x, y in zip(aug[r], aug[col])]
    return [aug[i][n] for i in range(n)]


def nullspace(matrix: list[list[Fr]]) -> list[list[Fr]]:
    """Exact rational kernel basis by Gauss-Jordan elimination."""
    rows = [row[:] for row in matrix]
    cols = len(rows[0])
    pivots: list[int] = []
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        inv = 1 / rows[r][c]
        rows[r] = [x * inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                factor = rows[i][c]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
        if r == len(rows):
            break
    basis = []
    for free in (c for c in range(cols) if c not in pivots):
        vec = [Fr(0)] * cols
        vec[free] = Fr(1)
        for i, p in enumerate(pivots):
            vec[p] = -rows[i][free]
        basis.append(vec)
    return basis


def primitive(vec: list[Fr]) -> list[int]:
    lcm = 1
    for x in vec:
        lcm = lcm * x.denominator // math.gcd(lcm, x.denominator)
    ints = [int(x * lcm) for x in vec]
    g = 0
    for x in ints:
        g = math.gcd(g, x)
    return [x // g for x in ints]


# --------------------------------------------------------------------------
# 1. ENC-0001
# --------------------------------------------------------------------------

def log_moment_direct(a: int, n: int) -> Fr:
    """I_n as the finite binomial sum, not through the recurrence."""
    return sum(Fr((-1) ** j * math.comb(n, j), (a + 2 * j) ** 2) for j in range(n + 1))


def chebyshev_t3(n: int) -> int:
    """T_n(3) = ((3+sqrt 8)^n + (3-sqrt 8)^n)/2, an integer."""
    prev, cur = 1, 3
    if n == 0:
        return 1
    for _ in range(n - 1):
        prev, cur = cur, 6 * cur - prev
    return cur


def cvz_enclosure(k: int, n: int) -> tuple[Fr, Fr]:
    """Cohen-Rodriguez Villegas-Zagier acceleration, exact rationals.

    For a_j = int_0^1 x^j dmu with mu positive, |S - S_n| <= S/d_n <= a_0/d_n.
    Here a_j = (2k+1+2j)^(-2) is the j-th moment of x^{k-1/2}(-log x)/4.
    """
    a = 2 * k + 1
    d = chebyshev_t3(n)
    b, c, s = Fr(-1), Fr(-d), Fr(0)
    for j in range(n):
        c = b - c
        s += c * Fr(1, (a + 2 * j) ** 2)
        b = b * (j + n) * (j - n) / (Fr(2 * j + 1, 2) * (j + 1))
    centre, radius = s / d, Fr(1, a * a * d)
    return centre - radius, centre + radius


def section_enc() -> None:
    say("== 1. ENC-0001: strict rational enclosure of the shifted tail ==")
    shifts = (0, 1, 2, 3, 7, 20, 55, 200)
    sizes = (0, 1, 2, 3, 5, 8, 16, 32, 64, 128)
    cases = 0
    for k in shifts:
        a = 2 * k + 1
        moments = [log_moment_direct(a, n) for n in range(max(sizes) + 1)]
        plain, harmonic = Fr(1, a), Fr(1, a)
        for n in range(max(sizes) + 1):
            if n:
                plain *= Fr(2 * n, a + 2 * n)
                harmonic += Fr(1, a + 2 * n)
            require(moments[n] == plain * harmonic, "I_n = J_n * sum_{i<=n} 1/(a+2i) with J_n = 2^n n!/prod(a+2i)")
        # crude two-sided control of the accelerated enclosure itself
        partial, brute = Fr(0), []
        for j in range(400):
            partial += Fr((-1) ** j, (a + 2 * j) ** 2)
            brute.append(partial)
        lo, hi = cvz_enclosure(k, 260)
        require(brute[399] < lo < hi < brute[398], "accelerated control inside alternating bracket")
        for size in sizes:
            total = sum(moments[n] / 2 ** (n + 1) for n in range(size))
            lower = total + moments[size] / 2 ** (size + 1)
            upper = total + moments[size] / 2**size
            require(shared_enclosure(size, offset=k) == (lower, upper), "shared routine equals direct binomial sums")
            require(lower < lo and hi < upper, "strict enclosure against the independent control")
            require(upper - lower <= Fr(1, a * a * 2 ** (size + 1)), "width bound")
            require((upper - lower == Fr(1, a * a * 2 ** (size + 1))) == (size == 0), "width equality only at N=0")
            cases += 1
    say(f"shifts k={list(shifts)}; truncations N={list(sizes)}")
    say(f"{cases} pairs: shared routine == direct binomial sums; independent accelerated interval strictly inside; width bound holds, with equality exactly at N=0")
    say("closed form I_n = J_n * sum_(i<=n) 1/(a+2i), J_n = 2^n n!/(a(a+2)...(a+2n)), equals the binomial sums for all n <= 128 at every shift")
    for k in range(40):
        lo0, hi0 = shared_enclosure(48, offset=k)
        lo1, hi1 = shared_enclosure(48, offset=k + 1)
        target = Fr(1, (2 * k + 1) ** 2)
        require(lo0 + lo1 < target < hi0 + hi1, "u_k + u_{k+1} = (2k+1)^-2 lies inside the sum interval")
    say("40 adjacent shifts: (2k+1)^-2 lies strictly inside [L_k+L_{k+1}, U_k+U_{k+1}] at N=48")
    lower, upper = shared_enclosure(64)
    scale = 10**22
    floor_lower = lower.numerator * scale // lower.denominator
    ceil_upper = -((-upper.numerator * scale) // upper.denominator)
    say(f"k=0, N=64: floor(10^22 L)={floor_lower}, ceil(10^22 U)={ceil_upper}")
    require((floor_lower, ceil_upper) == (9159655941772190150455, 9159655941772190150547), "published decimals")
    lo, hi = cvz_enclosure(0, 110)
    digits = 10**40
    say(f"independent control: {lo.numerator * digits // lo.denominator} < 10^40 G < {-((-hi.numerator * digits) // hi.denominator)}")
    rng = random.Random(1)
    horner = 0
    for bounds in (shared_enclosure(6), shared_enclosure(40), (Fr(-1, 3), Fr(1, 2)), (Fr(-5, 4), Fr(-1, 7))):
        for _ in range(60):
            coefficients = [rng.randint(-50, 50) for _ in range(rng.randint(1, 9))]
            got = shared_polynomial_interval(coefficients, bounds)
            require(got == poly_interval([Fr(c) for c in coefficients], bounds), "interval Horner equals the reviewer's routine")
            for j in range(5):
                point = bounds[0] + (bounds[1] - bounds[0]) * Fr(j, 4)
                exact = sum(c * point**e for e, c in enumerate(coefficients))
                require(got[0] <= exact <= got[1], "interval Horner contains exact values")
            horner += 1
    say(f"interval Horner step used with the enclosure: {horner} random integer polynomials on 4 intervals (two straddling or left of zero) agree with an independent routine and contain 5 exact rational values each")
    say()


# --------------------------------------------------------------------------
# 2. DET-0001
# --------------------------------------------------------------------------

def bareiss(matrix: list[list[int]]) -> int:
    m = [row[:] for row in matrix]
    n, sign, prev = len(m), 1, 1
    for k in range(n - 1):
        if m[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if m[i][k] != 0), None)
            if swap is None:
                return 0
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) // prev
        prev = m[k][k]
    return sign * m[-1][-1]


def resultant(q: list[int], p: list[int]) -> int:
    """Res(Q,P) from the Sylvester determinant; ascending coefficient lists."""
    dq, dp = len(q) - 1, len(p) - 1
    if dp == 0:
        return p[0] ** dq
    size = dq + dp
    rows = []
    for i in range(dp):
        rows.append([0] * i + q[::-1] + [0] * (size - dq - 1 - i))
    for i in range(dq):
        rows.append([0] * i + p[::-1] + [0] * (size - dp - 1 - i))
    return bareiss(rows)


def roots(poly: list[int]) -> list[complex]:
    """Durand-Kerner on the monic normalisation; numerical illustration only."""
    degree = len(poly) - 1
    monic = [c / poly[-1] for c in poly]
    zs = [complex(0.4, 0.9) ** i for i in range(degree)]
    for _ in range(600):
        new = []
        for i, z in enumerate(zs):
            value = sum(c * z**e for e, c in enumerate(monic))
            denom = 1
            for j, other in enumerate(zs):
                if j != i:
                    denom *= z - other
            new.append(z - value / denom)
        zs = new
    return zs


def section_det() -> None:
    say("== 2. DET-0001: resultant lower bound ==")
    rng = random.Random(20261211)
    # Irreducible primitive Q, ascending coefficients (Eisenstein or degree <= 3 without rational root).
    candidates = [
        [-1, 2], [2, 3], [-2, 0, 1], [1, -3, 1], [-1, -2, 2], [-2, 0, 0, 1], [-1, -1, 0, 1],
        [-1, -6, 0, 8], [-2, 0, 0, 0, 1], [3, 3, 0, 0, 2], [2, -4, 0, 0, 0, 1],
    ]
    worst, checked, zero_res = None, 0, 0
    for q in candidates:
        t = len(q) - 1
        zs = roots(q)
        real = [z for z in zs if abs(z.imag) < 1e-9]
        alpha = min(real, key=lambda z: abs(z)) if real else zs[0]
        others = [z for z in zs if z is not alpha]
        cq = abs(q[-1]) * math.prod(max(1.0, abs(z)) for z in others)
        for _ in range(60):
            m = rng.randint(0, 6)
            p = [rng.randint(-9, 9) for _ in range(m)] + [rng.choice([-9, -5, -2, -1, 1, 2, 5, 9])]
            res = resultant(q, p)
            value = abs(sum(c * alpha**e for e, c in enumerate(p)))
            if res == 0:
                zero_res += 1
                continue
            product = abs(q[-1]) ** m * math.prod(abs(sum(c * z**e for e, c in enumerate(p))) for z in zs)
            require(abs(product - abs(res)) <= 1e-6 * abs(res), "product formula")
            h = sum(abs(c) for c in p)
            ratio = value * h ** (t - 1) * cq**m
            require(ratio >= 1 - 1e-9, "score bound")
            if m >= 1 and t >= 2:
                worst = ratio if worst is None else min(worst, ratio)
            checked += 1
    say(f"{checked} random pairs (deg Q <= 5, deg P <= 6): |Res| is a nonzero integer equal to |a|^m prod|P(alpha_j)| numerically; zero resultants met: {zero_res}")
    say(f"smallest observed |P(alpha)| h^(t-1) C_Q^m over deg Q >= 2, deg P >= 1: {sig(worst, 4)} (the theorem says >= 1)")
    # exact boundary cases
    for num, den in ((1, 2), (-2, 3), (7, 5)):
        for _ in range(40):
            m = rng.randint(0, 7)
            p = [rng.randint(-9, 9) for _ in range(m)] + [rng.randint(1, 9)]
            value = abs(sum(Fr(c) * Fr(num, den) ** e for e, c in enumerate(p)))
            require(value == 0 or value >= Fr(1, den**m), "degree-one case is exact")
            require(abs(resultant([-num, den], p)) == value * den**m, "degree-one resultant")
    say("t=1 (120 exact cases): P(p/q) != 0 implies |P(p/q)| >= q^(-m), with |Res| = q^m |P(p/q)| exactly")
    # sharpness and the growing-degree cost: Q = X^2-3X+1, alpha = small root, P = X^m
    for m in (1, 5, 20, 60):
        require(resultant([1, -3, 1], [0] * m + [1]) == 1, "Res(X^2-3X+1, X^m) = 1")
    say("equality case: Q=X^2-3X+1, P=X^m has Res=1 for m=1,5,20,60, so |P(alpha)| ||P||_1 = C_Q^(-m) -> 0 with nonzero values:")
    say("  with unbounded degree a vanishing score does not exclude degree two; the factor C_Q^m is necessary")
    say()


# --------------------------------------------------------------------------
# 3. PR #46, Theorem 1 (high-power forms)
# --------------------------------------------------------------------------

def germ(size: int) -> list[Fr]:
    """Taylor coefficients of f(u) = F(u/(2-u)) at 0, by the binomial transform."""
    out = [Fr(1)]
    for k in range(1, size):
        total = sum(Fr((-1) ** q * math.comb(k - 1, q - 1), (2 * q + 1) ** 2) for q in range(1, k + 1))
        out.append(total / 2**k)
    return out


def germ_by_composition(size: int) -> list[Fr]:
    z = [Fr(0)] + [Fr(1, 2**m) for m in range(1, size)]
    power, out = [Fr(1)] + [Fr(0)] * (size - 1), [Fr(0)] * size
    for r in range(size):
        coefficient = Fr((-1) ** r, (2 * r + 1) ** 2)
        out = [x + coefficient * y for x, y in zip(out, power)]
        power = series_mul(power, z, size)
    return out


def germ_closed_form(k: int) -> Fr:
    """Reviewer's formula: [t^k]E = -2^(k-1)(k-1)!/(3*5*...*(2k+1)) * sum_{i<=k} 1/(2i+1)."""
    if k == 0:
        return Fr(1)
    odd = math.prod(2 * i + 1 for i in range(1, k + 1))
    harmonic = sum(Fr(1, 2 * i + 1) for i in range(1, k + 1))
    return -Fr(2 ** (k - 1) * math.factorial(k - 1), odd) * harmonic / 2**k


def odd_lcm(limit: int) -> int:
    out = 1
    for d in range(1, limit + 1, 2):
        out = out * d // math.gcd(out, d)
    return out


def clearing(s: int, k: int) -> int:
    return math.prod(odd_lcm((2 * k + s) // a) ** 2 for a in range(1, s + 1))


def taylor_matrix(n: int, s: int, rows: int, powers: list[list[Fr]], first_row: int = 0) -> list[list[Fr]]:
    """Rows k: coefficients of u^k in (u-1)^i f(u)^a, columns ordered by (i, a)."""
    out = []
    for k in range(first_row, first_row + rows):
        row = []
        for i in range(n + 1):
            for a in range(s + 1):
                row.append(sum(math.comb(i, l) * (-1) ** (i - l) * powers[a][k - l] for l in range(min(i, k) + 1)))
        out.append(row)
    return out


def independent_rows(matrix: list[list[Fr]]) -> list[list[Fr]]:
    kept, reduced = [], []
    for row in matrix:
        work = row[:]
        for pivot_col, base in reduced:
            if work[pivot_col] != 0:
                factor = work[pivot_col]
                work = [x - factor * y for x, y in zip(work, base)]
        pivot_col = next((c for c, x in enumerate(work) if x != 0), None)
        if pivot_col is not None:
            inv = 1 / work[pivot_col]
            reduced.append((pivot_col, [x * inv for x in work]))
            kept.append(row)
    return kept


def project_to_kernel(matrix: list[list[Fr]], target: list[Fr]) -> list[Fr]:
    """Orthogonal projection of target onto ker(matrix), exactly."""
    rows = independent_rows(matrix)
    gram = [[sum(x * y for x, y in zip(r1, r2)) for r2 in rows] for r1 in rows]
    rhs = [sum(x * y for x, y in zip(r, target)) for r in rows]
    weights = solve(gram, rhs)
    out = target[:]
    for weight, row in zip(weights, rows):
        out = [x - weight * y for x, y in zip(out, row)]
    return out


def catalan_interval(terms: int = 200) -> tuple[Fr, Fr]:
    a, moments_j, moments_i = 1, Fr(1), Fr(1)
    total = Fr(0)
    for n in range(1, terms + 1):
        total += moments_i / 2**n
        factor = Fr(2 * n, a + 2 * n)
        moments_i = factor * (moments_i + moments_j / (a + 2 * n))
        moments_j *= factor
    return total + moments_i / 2 ** (terms + 1), total + moments_i / 2**terms


def log_abs_interval(bounds: tuple[Fr, Fr]) -> tuple[float, float]:
    """Floating logs of the smallest and largest absolute value in a sign-definite interval."""
    low, high = bounds
    require(low > 0 or high < 0, "endpoint value interval excludes zero")
    small, large = (low, high) if low > 0 else (-high, -low)
    return log_fraction(small), log_fraction(large)


def log_fraction(q: Fr) -> float:
    return math.log(q.numerator) - math.log(q.denominator)


X_SLIT = 3 - math.sqrt(8)


def rate_fixed_ratio(lam: float) -> float:
    """A(lambda) of transfer.md (1)."""
    v = min(lam / 2, 1 / math.sqrt(2))
    return lam * math.log((1 + v) / (1 - v)) + 2 * math.log(1 - v * v)


def section_high_power() -> None:
    say("== 3. PR #46 Theorem 1: Taylor data, clearing and endpoint estimate ==")
    size, smax = 48, 4
    f = germ(size)
    require(f[:14] == germ_by_composition(14), "binomial transform equals explicit composition")
    require(all(f[k] == germ_closed_form(k) for k in range(size)), "closed form for the Taylor coefficients")
    require(f[1] == Fr(-1, 18), "f'(0) = -1/18")
    e = [f[k] * 2**k for k in range(size)]
    require(all(x < 0 for x in e[1:]), "moment differences are negative")
    mu = 1 + sum(e[1:])
    require(0 < mu < 1, "mu_k stays in (0,1)")
    say(f"{size} coefficients: binomial transform == explicit composition (first 14) == closed form")
    say(f"  [t^k]E = -2^(k-1)(k-1)!/(3*5*...*(2k+1)) * sum_(i<=k) 1/(2i+1); all negative for k>=1; partial absolute sum = 2 - mu_{size - 1}, mu_{size - 1} = {sig(float(mu), 5)}")
    powers = [[Fr(1)] + [Fr(0)] * (size - 1)]
    for _ in range(smax):
        powers.append(series_mul(powers[-1], f, size))
    for a in range(smax + 1):
        for r in range(size):
            require(abs(powers[a][r]) <= Fr(2**a, 2**r), "|[u^r] f^a| <= 2^a 2^-r")
    n_box = 8
    columns = 0
    for a in range(smax + 1):
        for i in range(n_box + 1):
            for r in range(size):
                value = abs(sum(math.comb(i, l) * (-1) ** (i - l) * powers[a][r - l] for l in range(min(i, r) + 1)))
                require(value <= Fr(2**a * 3**i, 2**r) and value <= 2 ** (a + i), "translated column bounds")
                columns += 1
    say(f"|[u^r] f^a| <= 2^a 2^-r for a<={smax}, r<{size}; {columns} translated entries obey both column bounds 2^a 3^i 2^-r and 2^(a+i)")
    worst2 = []
    for a in range(1, smax + 1):
        worst2.append(min(v2(x) for x in powers[a] if x != 0))
        require(worst2[-1] >= -a, "2^a f^a is 2-integral")
    for r in range(1, size):
        require(v2(f[r]) >= r - 2 - bin(r - 1).count("1"), "v_2([u^r]f) >= r - 2 - s_2(r-1)")
    say(f"dyadic place: v_2([u^r]f) >= r-2-s_2(r-1) for 1<=r<{size}; min_r v_2([u^r]f^a) for a=1..{smax}: {worst2} (so C_s = s clears the prime 2)")
    cleared = 0
    for s in range(1, smax + 1):
        for k in range(size):
            d = clearing(s, k)
            for b in range(1, s + 1):
                for r in range(k + 1):
                    require(d % odd_part(powers[b][r].denominator) == 0, "odd clearing denominator D_s(k)")
                    cleared += 1
    say(f"odd clearing: D_s(k) clears the odd denominators of [u^r] f^b for all b<=s<= {smax}, r<=k<{size} ({cleared} cases)")
    # prime number theorem rate, three sizes
    limit = 2 * 16000 + smax + 1
    sieve = bytearray([1]) * (limit + 1)
    log_lcm = [0.0] * (limit + 1)
    running = 0.0
    for v in range(2, limit + 1):
        if sieve[v]:
            for multiple in range(v * v, limit + 1, v):
                sieve[multiple] = 0
            if v > 2:
                power = v
                while power <= limit:
                    log_lcm[power] += math.log(v)
                    power *= v
    for v in range(1, limit + 1):
        running += log_lcm[v]
        log_lcm[v] = running
    rates = []
    for s in (1, 2, 4):
        harmonic = sum(1 / a for a in range(1, s + 1))
        rates.append([sig(2 * sum(log_lcm[(2 * k + s) // a] for a in range(1, s + 1)) / (4 * harmonic * k), 5) for k in (1000, 4000, 16000)])
    say(f"log D_s(k) / (4 H_s k) at k=1000, 4000, 16000: s=1 {rates[0]}, s=2 {rates[1]}, s=4 {rates[2]}")
    # where the existence threshold c(s, lambda) drops below an endpoint rate (numerical illustration)
    def smallest_power(rate) -> tuple[int, float, float]:
        previous = 0.0
        for s in range(1, 400):
            harmonic = sum(1 / a for a in range(1, s + 1))
            best = min(
                ((2 * harmonic * lam * lam + lam * math.log(2)) / (s + 1 - lam) - rate(lam), lam)
                for lam in (1 + (s - 1e-6) * i / 40000 for i in range(1, 40000))
            )
            if best[0] < 0:
                return s, best[0], previous
            previous = best[0]
        raise AssertionError("no decay regime found")

    own = smallest_power(lambda lam: lam * math.log(2) - math.log(3))
    conformal = smallest_power(rate_fixed_ratio)
    require(own[0] == 99 and conformal[0] == 13, "decay thresholds")
    say(f"decay regime (min over lambda of c(s,lambda) - rate): with Theorem 1's own rate L it is {sig(own[2], 3)} at s=98 and {sig(own[1], 3)} at s=99;")
    say(f"  with the conformal rate A(lambda) of the PR #59 estimate (1) it is {sig(conformal[2], 3)} at s=12 and {sig(conformal[1], 3)} at s=13. Decay first appears at s=99, resp. s=13")
    # genuine matched forms
    g_bounds = catalan_interval()
    g_mid = (g_bounds[0] + g_bounds[1]) / 2
    say("matched forms (bidegree (n,s), contact M): explicit bound B1 = U H 2^s 3^n 2^(1-M), conformal bound B2 = (n+1)(s+1) H (4/3)^s exp(-n A(M/n))")
    for s, n, contact in ((1, 6, 10), (2, 5, 10), (3, 4, 10), (2, 8, 14)):
        unknowns = (s + 1) * (n + 1)
        depth = contact + 30
        fs = germ(depth)
        pw = [[Fr(1)] + [Fr(0)] * (depth - 1)]
        for _ in range(s):
            pw.append(series_mul(pw[-1], fs, depth))
        matrix = taylor_matrix(n, s, contact, pw)
        basis = nullspace(matrix)
        candidates = [primitive(vec) for vec in basis[:3]]
        candidates.append(primitive([sum(col) for col in zip(*basis)]))
        tail_rows = taylor_matrix(n, s, depth - contact, pw, first_row=contact)
        tails = 0
        for vec in candidates:
            require(all(sum(x * y for x, y in zip(row, vec)) == 0 for row in matrix), "kernel vector")
            strip = next(i for i in range(n + 1) if any(vec[i * (s + 1) + a] for a in range(s + 1)))
            w = [Fr(vec[strip * (s + 1) + a]) for a in range(s + 1)]
            height = max(abs(x) for x in vec)
            value = poly_interval(w, g_bounds)
            bound = Fr(unknowns * height * 2**s * 3**n * 2, 2**contact)
            require(max(abs(value[0]), abs(value[1])) <= bound, "explicit form of estimate (1)")
            if strip == 0:
                partial = sum(sum(x * y for x, y in zip(row, vec)) for row in tail_rows)
                tail = Fr(unknowns * height * 2**s * 3**n * 2, 2**depth)
                require(value[0] - tail <= partial <= value[1] + tail, "Taylor tail sums to the endpoint value")
                tails += 1
        target = [Fr(0)] * unknowns
        for a in range(s + 1):
            target[a] = g_mid**a
        extremal = project_to_kernel(matrix, target)
        require(all(sum(x * y for x, y in zip(row, extremal)) == 0 for row in matrix), "projected vector is matched")
        height = max(abs(x) for x in extremal)
        value = log_abs_interval(poly_interval(extremal[: s + 1], g_bounds))
        log_h = log_fraction(height)
        b1 = math.log(unknowns * 2**s * 2) + n * math.log(3) - contact * math.log(2)
        b2 = math.log((n + 1) * (s + 1)) + s * math.log(4 / 3) - n * rate_fixed_ratio(contact / n)
        require(value[1] - log_h <= min(b1, b2), "both bounds on the Euclidean-extremal matched form")
        say(f"  (s,n,M)=({s},{n},{contact}): kernel dim {len(basis)}; {len(candidates)} integer forms pass B1, {tails} of them (those with P(0,X) != 0 before stripping y) also the tail identity R(1)=W(G); extremal form: log(|W(G)|/H) = {sig(value[1] - log_h, 5)} <= log(B2/H) = {sig(b2, 5)} <= log(B1/H) = {sig(b1, 5)}")
    say()


# --------------------------------------------------------------------------
# 4. PR #59 transfer theorem (with the PR #55 branch bound and PR #50 scalar extremum)
# --------------------------------------------------------------------------

def chart_constants(rho: float):
    k = rho / (1 + math.sqrt(1 + rho * rho))
    r = math.sqrt(1 + rho * rho) - 1

    def b_real(t: float) -> float:
        q = t + math.sqrt(t * t + rho * rho)
        return math.sqrt(q * q - r * r)

    return k, r, b_real


def chart(zeta: complex, rho: float):
    """zeta in the unit disk -> (w, z, q, b) for the cut domain of transfer.md."""
    _, r, b_real = chart_constants(rho)
    b = b_real(1.0) * (1 + zeta) / (1 - zeta)
    q = cmath.sqrt(b * b + r * r)
    z = (q - rho * rho / q) / 2
    return (z - 1) / (z + 1), z, q, b


def dec_b(t: Decimal, rho: Decimal) -> Decimal:
    r = (1 + rho * rho).sqrt() - 1
    q = t + (t * t + rho * rho).sqrt()
    return (q * q - r * r).sqrt()


def log_bound_4(n: int, m: int, contact: int, rho: Decimal, c: Decimal) -> Decimal:
    """log of the right side of transfer.md (4) divided by H."""
    big_t = 1 / (1 - 2 * c)
    w_star = c / (1 - c)
    b0, b1, bt = dec_b(Decimal(0), rho), dec_b(Decimal(1), rho), dec_b(big_t, rho)
    h_t = (bt - b1) / (bt + b1) * (big_t + 1) / (big_t - 1)
    out = (4 / c).ln() + Decimal(m + 1).ln() + m * (Decimal(4) / 3).ln() - 2 * (1 + w_star).ln()
    return out - (n + 2) * h_t.ln() + contact * ((bt - b0) / (bt + b0)).ln()


def scalar_extremal(n: int, contact: int) -> list[Fr]:
    """Least Euclidean norm B with B(0)=1 and (1+y)^contact | B, deg B <= n (exact)."""
    d = n - contact
    gram = [[Fr(math.comb(2 * contact, contact + i - j)) if 0 <= contact + i - j <= 2 * contact else Fr(0)
             for j in range(d + 1)] for i in range(d + 1)]
    x = [Fr(1)]
    if d:
        x += solve([row[1:] for row in gram[1:]], [-row[0] for row in gram[1:]])
    binomial = [Fr(math.comb(contact, l)) for l in range(contact + 1)]
    return series_mul(x, binomial, n + 1)


def simpson(function, upper: float, steps: int) -> complex:
    h = upper / steps
    total = function(0.0) + function(upper)
    for i in range(1, steps):
        total += (4 if i % 2 else 2) * function(i * h)
    return total * h / 3


def chi_continued(q: complex) -> complex:
    """D(q) = q * int_0^1 (-log t)/(1 - q^2 t^2) dt with t = exp(-x); valid when q^2 is not in [1, inf)."""
    return q * simpson(lambda x: x * math.exp(-x) / (1 - q * q * math.exp(-2 * x)), 60.0, 120000)


def branch_value(z: complex) -> complex:
    """Principal F(z) = int_0^inf x e^-x / (1 + z e^-2x) dx, valid off (-inf, -1]."""
    return simpson(lambda x: x * math.exp(-x) / (1 + z * math.exp(-2 * x)), 60.0, 6000)


def pointwise_log_bound(y: complex, n: int, m: int, contact: int, rho: float, c: float) -> float:
    """log of the pointwise form of transfer.md (3)-(4), divided by H, at a complex point y."""
    _, r, b_real = chart_constants(rho)
    w = (y + c) / (1 - c)
    z = (1 + w) / (1 - w)
    root = cmath.sqrt(z * z + rho * rho)
    q = z + root if (z + root).real > 0 else z - root
    b = cmath.sqrt(q * q - r * r)
    zeta = (b - b_real(1.0)) / (b + b_real(1.0))
    blaschke = abs((b - b_real(0.0)) / (b + b_real(0.0)))
    return (math.log(4 / c) + math.log(m + 1) + m * math.log(4 / 3) - 2 * math.log(abs(1 + w))
            - (n + 2) * math.log(abs(zeta / w)) + contact * math.log(blaschke))


def disk_points(radius: float, count: int) -> list[complex]:
    """Points on the circle |y| = radius and on the concentric circle of half that radius."""
    outer = [cmath.rect(radius, 2 * math.pi * j / count + 0.1) for j in range(count)]
    return outer + [point / 2 for point in outer]


def section_transfer() -> None:
    say("== 4. PR #59 transfer: charts, branch bound, estimates (1)-(4), sharpness ==")
    rng = random.Random(59)
    worst_inverse = worst_modulus = worst_derivative = worst_zero = worst_star = 0.0
    worst_boundary = 10.0
    for rho in (0.05, 0.3, 1.0, 2.5, 8.0):
        k, r, b_real = chart_constants(rho)
        v = k / math.sqrt(1 + k * k)
        require(abs(b_real(0.0) / b_real(1.0) - v) < 1e-12, "b(0)/b(1) = k/sqrt(1+k^2)")
        step = 1e-5
        derivative = (chart(step, rho)[0] - chart(-step, rho)[0]) / (2 * step)
        worst_derivative = max(worst_derivative, abs(derivative - (1 + k * k) ** 2))
        worst_zero = max(worst_zero, abs(chart(-(1 - v) / (1 + v), rho)[0] + 1))
        for c in (1 / 8, 1 / 40, 1 / 500):
            big_t = 1 / (1 - 2 * c)
            zeta_star = (b_real(big_t) - b_real(1.0)) / (b_real(big_t) + b_real(1.0))
            worst_star = max(worst_star, abs(chart(zeta_star, rho)[0] - c / (1 - c)))
        for _ in range(400):
            zeta = cmath.rect(0.999 * math.sqrt(rng.random()), 2 * math.pi * rng.random())
            w, z, q, b = chart(zeta, rho)
            root = cmath.sqrt(z * z + rho * rho)
            q_back = z + root if (z + root).real > 0 else z - root
            b_back = cmath.sqrt(q_back * q_back - r * r)
            worst_inverse = max(worst_inverse, abs(q_back - q) / abs(q), abs(b_back - b) / abs(b))
            for degree, i in ((7, 0), (7, 3), (7, 7), (40, 11)):
                worst_modulus = max(worst_modulus, abs(zeta) ** degree * abs(w) ** (i - degree))
        for j in range(1, 400):
            theta = 2 * math.pi * j / 400
            zeta = cmath.rect(1 - 1e-9, theta)
            worst_boundary = min(worst_boundary, abs(chart(zeta, rho)[0]))
    require(worst_inverse < 1e-9 and worst_modulus <= 1 + 1e-9 and worst_boundary > 1 - 1e-6, "chart checks")
    require(worst_derivative < 1e-6 and worst_zero < 1e-9 and worst_star < 1e-9, "chart constants")
    say("conformal chart, rho in {0.05, 0.3, 1, 2.5, 8}: inverse maps reproduce (q,b) on 2000 interior points; phi'(0)=(1+k^2)^2, phi(zeta_0)=-1 and phi(zeta_*)=c/(1-c) hold numerically;")
    say(f"  max |zeta^n w^(i-n)| over samples = {sig(worst_modulus, 6)} (<= 1); min |w| at |zeta|=1-1e-9 = {sig(worst_boundary, 6)} (boundary values have |w| >= 1)")
    # branch bound: reflection identity by quadrature, then the 100 exact comparisons
    worst_identity = 0.0
    for q in (complex(1.5, 0.5), complex(0.6, 0.3), complex(1.2, 0.2), complex(3.0, 1.0)):
        left = chi_continued(q) + chi_continued(1 / q)
        right = math.pi**2 / 4 + 0.5j * math.pi * cmath.log(q)
        worst_identity = max(worst_identity, abs(left - right))
    require(worst_identity < 1e-8, "D(q)+D(1/q) = 2D(1) + (pi i/2) log q in the first quadrant")
    say(f"branch bound: D(q)+D(1/q) = pi^2/4 + (pi i/2) log q checked by quadrature at 4 first-quadrant points (max defect {worst_identity:.1e})")
    worst_margin = None
    for i in range(100):
        a, b = 1 + Fr(i, 100), 1 + Fr(i + 1, 100)
        real = Fr(247, 100) / a - sum(Fr(1, (2 * k + 1) ** 2) / b ** (2 * k + 2) for k in range(16))
        imag = Fr(11, 7) / a * (b - 1) * (1 + 1 / b) / 2
        margin = Fr(16, 9) - real * real - imag * imag
        require(real > 0 and margin > 0, "R^2 + I^2 < 16/9 on each subinterval")
        worst_margin = margin if worst_margin is None else min(worst_margin, margin)
    require(Fr(247, 200) - Fr(1, 4) == Fr(197, 200) and Fr(197, 200) ** 2 + Fr(3, 5) ** 2 < Fr(16, 9), "r >= 2 comparison")
    require(Fr(22, 7) * 3 / 16 < Fr(3, 5), "pi/(2e) < 3/5 from pi < 22/7 and e > 8/3")
    best, where = 0.0, 0.0
    for i in range(0, 1101):
        r = 1.05 + i / 2000
        x, chi, term, k = 1 / r, 0.0, 1.0, 0
        while True:
            term = x ** (2 * k + 1) / (2 * k + 1) ** 2
            chi += term
            if term < 1e-18:
                break
            k += 1
        modulus = math.hypot((math.pi**2 / 4 - chi) / r, math.pi * math.log(r) / (2 * r))
        if modulus > best:
            best, where = modulus, r
    say(f"  100 exact rational comparisons R^2+I^2 < 16/9 on [1,2] reproduced (smallest margin {sig(float(worst_margin), 4)}); numerical maximum of the two-bank modulus {sig(best, 6)} at r = {sig(where, 4)} < 4/3")
    # scalar extremum: exact formula
    exact_cases = 0
    for n in range(1, 19):
        for contact in range(0, n + 1):
            b = scalar_extremal(n, contact)
            require(b[0] == 1, "B(0) = 1")
            if contact:
                shifted = [sum(Fr(math.comb(l, j)) * (-1) ** (l - j) * b[l] for l in range(j, n + 1)) for j in range(contact)]
                require(all(x == 0 for x in shifted), "(1+y)^M divides B")
            norm = sum(x * x for x in b)
            require(norm == Fr(math.factorial(n - contact) * math.factorial(n + contact), math.factorial(n) ** 2), "extremal norm")
            exact_cases += 1
    say(f"scalar extremum: least squared norm = (n-M)!(n+M)!/(n!)^2 exactly in all {exact_cases} cases 0<=M<=n<=18")
    getcontext().prec = 60
    complex_margins: list[float] = []
    complex_points = 0
    say("fixed-ratio estimate (1) and uniform estimate (4) on extremal forms; margins are log(bound) - log|W(G)| and must be >= 0")
    for n, contact in ((24, 6), (36, 9), (48, 12), (48, 24), (60, 10)):
        b = scalar_extremal(n, contact)
        log_h = log_fraction(max(abs(x) for x in b))
        radius = contact * contact / n
        margin1 = math.log(n + 1) + log_h - n * rate_fixed_ratio(contact / n)
        margins4 = []
        for c in (Decimal(1) / 8, Decimal(1) / (8 * (1 + Decimal(contact * contact) / n))):
            margins4.append(float(log_bound_4(n, 0, contact, Decimal(contact) / n, c)) + log_h)
        require(margin1 >= 0 and min(margins4) >= 0, "estimates on the scalar extremal")
        say(f"  scalar (n,M)=({n},{contact}), R={sig(radius, 4)}: log H = {sig(log_h, 5)}; margin (1) = {sig(margin1, 4)}; margin (4) at c=1/8, 1/(8(1+R)) = {sig(margins4[0], 4)}, {sig(margins4[1], 4)}")
        floats = [float(x) for x in b]
        for c in (1 / (8 * (1 + radius)), 1 / 16):
            for y in disk_points(c / 2, 24):
                value = abs(sum(coefficient * y**power for power, coefficient in enumerate(floats)))
                complex_margins.append(pointwise_log_bound(y, n, 0, contact, contact / n, c) + log_h - math.log(value))
                complex_points += 1
    g_bounds = catalan_interval()
    g_mid = (g_bounds[0] + g_bounds[1]) / 2
    for n, m, contact in ((12, 1, 6), (20, 1, 6), (20, 2, 8), (30, 1, 8), (16, 3, 16)):
        depth = contact
        fs = germ(depth)
        pw = [[Fr(1)] + [Fr(0)] * (depth - 1)]
        for _ in range(m):
            pw.append(series_mul(pw[-1], fs, depth))
        matrix = taylor_matrix(n, m, contact, pw)
        target = [Fr(0)] * ((n + 1) * (m + 1))
        for a in range(m + 1):
            target[a] = g_mid**a
        form = project_to_kernel(matrix, target)
        require(all(sum(x * y for x, y in zip(row, form)) == 0 for row in matrix), "mixed extremal is matched")
        log_ratio = log_abs_interval(poly_interval(form[: m + 1], g_bounds))[1] - log_fraction(max(abs(x) for x in form))
        margin1 = math.log((n + 1) * (m + 1)) + m * math.log(4 / 3) - n * rate_fixed_ratio(contact / n) - log_ratio
        margins4 = []
        for c in (Decimal(1) / 8, Decimal(1) / (8 * (1 + Decimal(contact * contact) / n))):
            margins4.append(float(log_bound_4(n, m, contact, Decimal(contact) / n, c)) - log_ratio)
        require(margin1 >= 0 and min(margins4) >= 0, "estimates on the mixed extremal")
        say(f"  mixed (n,m,M)=({n},{m},{contact}): log(|W(G)|/H) = {sig(log_ratio, 5)}; margin (1) = {sig(margin1, 4)}; margin (4) = {sig(margins4[0], 4)}, {sig(margins4[1], 4)}")
        floats = [float(x) for x in form]
        log_h = log_fraction(max(abs(x) for x in form))
        for c in (1 / (8 * (1 + contact * contact / n)), 1 / 16):
            for y in disk_points(c / 2, 4):
                germ_value = branch_value((1 + y) / (1 - y))
                value = abs(sum(floats[i * (m + 1) + a] * y**i * germ_value**a for i in range(n + 1) for a in range(m + 1)))
                complex_margins.append(pointwise_log_bound(y, n, m, contact, contact / n, c) + log_h - math.log(value))
                complex_points += 1
    require(abs(branch_value(1) - float(g_mid)) < 1e-8, "quadrature for the principal branch reproduces G")
    require(min(complex_margins) >= 0, "pointwise complex form of (3)-(4)")
    say(f"pointwise form of (3)-(4) at complex y, the extension PR #71 uses: |E(y)| <= (4/c)(m+1) H C^m |1+w|^-2 |h|^-(n+2) |Blaschke|^M holds at all {complex_points} sampled points")
    say(f"  with |y| = c/2 or c/4, for c = 1/(8(1+R)) and c = 1/16, on the ten forms above; smallest margin {sig(min(complex_margins), 4)}")
    worst_complex = [0.0, 0.0]
    for rho in (0.2, 0.1, 0.05):
        _, r, b_real = chart_constants(rho)
        for j in range(12):
            big_t = 1 + cmath.rect(2 / 9, 2 * math.pi * j / 12 + 0.1)
            root = cmath.sqrt(big_t * big_t + rho * rho)
            q = big_t + root
            bt = cmath.sqrt(q * q - r * r)
            h_t = (bt - b_real(1.0)) / (bt + b_real(1.0)) * (big_t + 1) / (big_t - 1)
            e1 = (-math.log(abs(h_t)) - rho * rho * (1 / big_t).real / 2) / rho**4
            e2 = (math.log(abs((bt + b_real(0.0)) / (bt - b_real(0.0)))) - rho * (1 / big_t).real) / rho**3
            worst_complex = [max(worst_complex[0], abs(e1)), max(worst_complex[1], abs(e2))]
    require(max(worst_complex) < 1, "complex expansions with Re(1/T)")
    say(f"  complex expansions on |T-1| = 2/9, rho = 0.2, 0.1, 0.05: |log|1/h_T| - rho^2 Re(1/T)/2| <= {sig(worst_complex[0], 3)} rho^4 and |log|(b(T)+b(0))/(b(T)-b(0))| - rho Re(1/T)| <= {sig(worst_complex[1], 3)} rho^3")
    say("expansions behind (2): e1 = (log(1/h_T) - rho^2/(2T))/rho^4 and e2 = (log((b(T)+b(0))/(b(T)-b(0))) - rho/T)/rho^3")
    for big_t in (Decimal(1) + Decimal(10) ** -8, Decimal("1.05"), Decimal(4) / 3):
        row = []
        for rho in (Decimal("0.2"), Decimal("0.05"), Decimal("0.0125")):
            b0, b1, bt = dec_b(Decimal(0), rho), dec_b(Decimal(1), rho), dec_b(big_t, rho)
            h_t = (bt - b1) / (bt + b1) * (big_t + 1) / (big_t - 1)
            e1 = (-h_t.ln() - rho * rho / (2 * big_t)) / rho**4
            e2 = (((bt + b0) / (bt - b0)).ln() - rho / big_t) / rho**3
            require(abs(e1) < 1 and abs(e2) < 1, "uniform remainders")
            row.append(f"({sig(float(e1), 4)}, {sig(float(e2), 4)})")
        say(f"  T = {sig(float(big_t), 9)}: (e1, e2) at rho = 0.2, 0.05, 0.0125: " + ", ".join(row))
    say("sharpness squeeze, scalar extremal B (never constructed): lower = (4) with |W(G)| = 1, upper = log ||B||_2 from the exact formula")
    for n, contact in ((10**4, 4 * 10**2), (10**6, 10**4), (10**8, 2 * 10**5), (10**10, 4 * 10**6)):
        radius = Decimal(contact) ** 2 / n
        upper = sum(math.log1p((2 * j - 1) / (n + 1 - j)) for j in range(1, contact + 1)) / 2
        lower = -float(log_bound_4(n, 0, contact, Decimal(contact) / n, 1 / (8 * (1 + radius))))
        require(lower <= upper, "estimate (4) is consistent with the extremal norm")
        say(f"  (n,M)=({n},{contact}), R={sig(float(radius), 4)}, M/n={sig(contact / n, 2)}: {sig(lower / float(radius), 5)} <= log H(B)/R <= {sig(upper / float(radius), 5)}")
    say("same squeeze with R < log n (the slowly growing regime of (2)); here upper = M^2/(2(n-M)) >= log ||B||_2 analytically")
    for exponent, lead, contact_exponent in ((100, 1, 51), (400, 2, 201)):
        getcontext().prec = 3 * exponent + 60
        n, contact = 10**exponent, lead * 10**contact_exponent
        radius = Decimal(contact) ** 2 / n
        lower = -log_bound_4(n, 0, contact, Decimal(contact) / n, 1 / (8 * (1 + radius)))
        upper = Decimal(contact) ** 2 / (2 * (n - contact))
        require(lower <= upper, "estimate (4) is consistent with the extremal norm at astronomically large n")
        say(f"  (n,M)=(10^{exponent},{lead}*10^{contact_exponent}), R={sig(float(radius), 4)}, log n={sig(exponent * math.log(10), 4)}: {sig(float(lower / radius), 5)} <= log H(B)/R <= {sig(float(upper / radius), 5)}")
    getcontext().prec = 60
    say()


# --------------------------------------------------------------------------
# 5. PR #55 all-index criterion
# --------------------------------------------------------------------------

def poly_trim(a: list[int]) -> list[int]:
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_mod(a: list[int], f: list[int], p: int) -> list[int]:
    a = [x % p for x in a]
    inverse = pow(f[-1], -1, p)
    while len(a) >= len(f):
        if a[-1]:
            factor = a[-1] * inverse % p
            shift = len(a) - len(f)
            for i, c in enumerate(f):
                a[shift + i] = (a[shift + i] - factor * c) % p
        a.pop()
    return poly_trim(a)


def poly_mulmod(a: list[int], b: list[int], f: list[int], p: int) -> list[int]:
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % p
    return poly_mod(out, f, p)


def poly_powmod(base: list[int], exponent: int, f: list[int], p: int) -> list[int]:
    result, base = [1], poly_mod(base[:], f, p)
    while exponent:
        if exponent & 1:
            result = poly_mulmod(result, base, f, p)
        base = poly_mulmod(base, base, f, p)
        exponent >>= 1
    return result


def poly_gcd(a: list[int], b: list[int], p: int) -> list[int]:
    a, b = poly_trim([x % p for x in a]), poly_trim([x % p for x in b])
    while b:
        a, b = b, poly_mod(a, b, p)
    return a


def rabin_irreducible(f: list[int], p: int) -> bool:
    degree = len(f) - 1
    frobenius = [[0, 1]]
    for _ in range(degree):
        frobenius.append(poly_powmod(frobenius[-1], p, f, p))
    if frobenius[degree] != [0, 1]:
        return False
    prime_divisors = [ell for ell in range(2, degree + 1) if degree % ell == 0 and all(ell % d for d in range(2, ell))]
    for ell in prime_divisors:
        difference = frobenius[degree // ell][:] + [0] * 2
        difference[1] = (difference[1] - 1) % p
        if len(poly_gcd(f, poly_trim(difference), p)) != 1:
            return False
    return True


def cyclotomic_three_power(j: int) -> list[int]:
    t = 3 ** (j - 1)
    out = [0] * (2 * t + 1)
    out[0] = out[t] = out[2 * t] = 1
    return out


def multiplicative_order(p: int, modulus: int) -> int:
    order, value = 1, p % modulus
    while value != 1:
        value = value * p % modulus
        order += 1
    return order


def section_all_index() -> None:
    say("== 5. PR #55 all-index criterion: residue, endpoint estimate, resultant step ==")
    for p in (2, 5, 41):
        require(all(multiplicative_order(p, 3**j) == 2 * 3 ** (j - 1) for j in range(1, 11)), "p generates (Z/3^j)^*")
        require(all(rabin_irreducible(cyclotomic_three_power(j), p) for j in range(1, 5)), "S_j irreducible mod p")
    say("p = 2, 5, 41: ord(p mod 3^j) = 2*3^(j-1) for j <= 10, and Rabin's test confirms S_j irreducible mod p for j <= 4 (degrees 2, 6, 18, 54)")
    require(not rabin_irreducible(cyclotomic_three_power(1), 7), "control p = 7")
    require(not rabin_irreducible(cyclotomic_three_power(2), 17) and rabin_irreducible(cyclotomic_three_power(1), 17), "control p = 17")
    say("controls: S_1 is reducible mod 7 (7 = 1 mod 3); S_2 is reducible mod 17 although 17 = -1 mod 3, because v_3(17^2-1) = 2")
    threshold = math.log(4) / math.log(3 + math.sqrt(8))
    rates = [sig(lam * math.log(3 + math.sqrt(8)) - math.log(4), 5) for lam in (7 / 8, 4 / 5, 19 / 24)]
    say(f"L_lambda at 7/8, 4/5, 19/24: {rates}; L_lambda > 0 exactly when lambda > log 4 / log(3+sqrt 8) = {sig(threshold, 6)}")
    rng = random.Random(55)
    worst_chart = 0.0
    for _ in range(2000):
        v = cmath.rect(math.sqrt(rng.random()), 2 * math.pi * rng.random())
        u = 8 * v / (1 + v) ** 2
        a = X_SLIT * (1 + v) ** 2 / (1 - X_SLIT * v) ** 2
        worst_chart = max(worst_chart, abs(a * (u - 1) - (v - X_SLIT) / (1 - X_SLIT * v)), abs(a) - 1)
    require(worst_chart < 1e-9, "a(v)(u(v)-1) is the Blaschke factor at x, and |a| <= 1")
    say("full-slit chart: a(v)(u(v)-1) = (v-x)/(1-xv) and |a(v)| <= 1 on 2000 disk points, so |a^n (u-1)^i| <= 1 for 0 <= i <= n")
    # resultant step on random integral lifts of the residue
    lifts = nonzero = 0
    targets = [[-1, 1], [-1, 2], [-2, 0, 1], [-1, 1, 1], [-2, 0, 0, 1], [1, 0, 0, 0, 1], [-1, -1, 0, 0, 0, 1], [2, -4, 0, 0, 0, 1]]
    for j, p in ((2, 5), (2, 41), (3, 5), (3, 2)):
        residue = cyclotomic_three_power(j)
        degree = len(residue) - 1
        for _ in range(25):
            w = [c + p * rng.randint(-3, 3) for c in residue]
            require(w[-1] % p == 1, "top coefficient is a unit modulo p, so the degree is exact")
            content = 0
            for c in w:
                content = math.gcd(content, c)
            require(content % p != 0, "content prime to p")
            for q in targets:
                if len(q) - 1 < degree:
                    require(resultant(q, w) != 0, "nonzero resultant with every lower-degree irreducible")
                    nonzero += 1
            lifts += 1
    say(f"{lifts} random integral lifts W = S_j + p V (j = 2, 3; deg W = m exactly): {nonzero} resultants with irreducible Q of degree < m are all nonzero integers")
    residue = cyclotomic_three_power(2)
    escaped = [0] * (len(residue) + 1)
    for i, c in enumerate(residue):
        escaped[i] += c
        escaped[i + 1] += 5 * c
    require(all((escaped[i] - (residue[i] if i < len(residue) else 0)) % 5 == 0 for i in range(len(escaped))), "(1+5X) S_2 = S_2 mod 5")
    require(resultant([1, 5], escaped) == 0, "degree-loss control: (1+5X) S_j leaves the box and has the root -1/5")
    say("degree control: (1+5X) S_j is congruent to S_j mod 5 but has degree m+1, outside the box, and vanishes at -1/5; the bound deg_X P <= m is used")
    say()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="compare with the saved output.txt")
    parser.add_argument("--write", action="store_true", help="rewrite output.txt")
    args = parser.parse_args()
    section_enc()
    section_det()
    section_high_power()
    section_transfer()
    section_all_index()
    text = "\n".join(OUT).rstrip() + "\n"
    target = pathlib.Path(__file__).with_name("output.txt")
    if args.write:
        target.write_text(text, encoding="utf-8", newline="\n")
    if args.check:
        saved = target.read_text(encoding="utf-8").replace("\r\n", "\n")
        if saved != text:
            sys.stdout.write(text)
            print("MISMATCH with output.txt")
            return 1
        print("challenge.py: all sections reproduced output.txt exactly")
        return 0
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

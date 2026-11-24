"""Finite, deterministic checks for dyadic Euler smoothing (Python 3.10+, stdlib)."""

from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path


def need(test, reason):
    if not test:
        raise ArithmeticError(reason)


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p::p] = bytes((limit - p * p) // p + 1)
    return [p for p in range(3, limit + 1) if flags[p]]


def f(p):
    return p * p - (1 if p % 4 == 1 else -1)


def factor(n, primes):
    out = Counter()
    for q in primes:
        if q * q > n:
            break
        while n % q == 0:
            out[q] += 1
            n //= q
    if n > 1:
        out[n] += 1
    return out


def odd(n):
    if not n:
        raise ValueError("expected nonzero gcd")
    return n // (n & -n)


def sparse_text(d):
    return "*".join(str(q) if j == 1 else f"{q}^{j}" for q, j in sorted(d.items())) or "1"


@dataclass
class Point:
    k: int  # t=k/2, so the half-open conventions are exact
    early: tuple
    late: tuple
    A: int
    B: int
    U: int
    V: int
    W: int
    C: Fraction
    den: int
    d: int
    e: int


def point(k, primes):
    early = tuple(primes[:bisect_right(primes, k // 2)])
    late = tuple(primes[len(early):bisect_right(primes, k)])
    A, B = prod(early) ** 2, prod(map(f, early))
    U, V = prod(late) ** 2, prod(map(f, late))
    W = 2 * U - V
    C = Fraction(U, V)
    need(W != 0, ("zero W", k))
    d = gcd(B, W)
    g = gcd(U, V)
    e = odd(gcd(B, abs(2 * C.numerator - C.denominator)))
    D = gcd(A * abs(W), B * V)
    need(D % d == 0 and D // d <= gcd(A, B * V) * gcd(2 * U, V),
         ("bounded extra cancellation", k))
    if V % 4 == 0 and B % 2 == 0:
        need(d % (2 * e) == 0 and 2 * g * e % d == 0, ("raw/reduced residual", k))
    den = B * V // D
    need(den == (2 * Fraction(A * U, B * V) - Fraction(A, B)).denominator,
         ("raw vs separately reduced extrapolate", k))
    return Point(k, early, late, A, B, U, V, W, C, den, d, e)


def crt_checks():
    total = 0
    for q in sieve(31):
        for j in (1, 2):
            mod = 4 * q ** j
            roots = [a for a in range(1, mod, 2) if f(a) % (q ** j) == 0]
            need(len(roots) == 2 + 2 * (q % 4 == 1)
                 and all(gcd(a, mod) == 1 for a in roots), ("CRT root count", q, j))
            if j == 1:
                lower = {a % (4 * q) for a in roots}
            else:
                need({a % (4 * q) for a in roots} == lower, ("Hensel lifts", q))
            total += len(roots)
    return total


def point_checks(P, facts):
    """Exact four-way decomposition, not an assertion that a finite cutoff is asymptotic."""
    counts, exponent = Counter(), Counter()
    witnesses = defaultdict(list)
    for p in P.early:
        for q, j in facts[p].items():
            counts[q] += 1
            exponent[q] += j
            if 2 * q > P.k:
                witnesses[q].append(p)
    need(prod(q ** j for q, j in exponent.items()) == P.B, ("factorization", P.k))
    y = isqrt(P.k // 2)  # diagnostic finite cut, NOT the asymptotic BV cutoff
    rest = P.d
    small = medium = transit = large = repeated = 1
    dfact = {}
    count_large = 0
    for q, j in exponent.items():
        v = 0
        while rest % q == 0:
            rest //= q
            v += 1
        if v:
            dfact[q] = v
        need(v <= j, ("residual exponent", P.k, q))
        if q > 2 and 2 * q <= P.k and P.V % q == 0:
            need(v == 0, ("protected prime", P.k, q))
        if 2 * q > P.k:  # q>t
            ps = witnesses[q]
            need(j == 1 and len(ps) == 1 and ps[0] % 4 == 3, ("unique odd earlier root", P.k, q))
            if q > P.k:
                need(max(facts[ps[0]]) == q and gcd(P.U * P.V, q) == 1,
                     ("large moving prime", P.k, q))
                if v:
                    count_large += 1
                    need(P.W % q == 0, ("large block congruence", P.k, q))
        if q > 2:
            first = min(v, counts[q])
            repeated *= q ** (v - first)
            if q <= y:
                small *= q ** first
            elif 2 * q <= P.k:
                medium *= q ** first
            elif q <= P.k:
                transit *= q ** first
            else:
                large *= q ** first
    need(rest == 1, ("unaccounted gcd", P.k))
    need(P.d == 2 ** dfact.get(2, 0) * small * medium * transit * large * repeated,
         ("exact partition", P.k))
    surplus = prod(q ** (j - counts[q]) for q, j in exponent.items() if q > 2)
    need(surplus % repeated == 0, ("higher-power budget", P.k))
    # No theorem is inferred from this finite association between the early classes and later block.
    all_small = [q for q in sieve(y)]
    protected = [q for q in all_small if any(r % (4 * q) == 1 for r in P.late)]
    need(all(P.V % q == 0 and P.d % q for q in protected), ("witness check", P.k))
    return (sparse_text(dfact), small, medium, transit, large, repeated, count_large,
            len(protected), len(all_small), surplus.bit_length())


def subset_injectivity(primes):
    """All subsets, built from individually reduced rationals, not logarithms."""
    seen = {Fraction(1)}
    for r in primes[:10]:
        factor_r = Fraction(r * r, f(r))
        new = {v * factor_r for v in seen}
        need(not (new & seen) and len(new) == len(seen), ("subset collision", r))
        seen.update(new)
    return len(seen)


def density_checks(X, primes, direct):
    grid = [point(k, primes) for k in range(2 * X, 4 * X + 1)]
    for p in grid:
        need(p.C == direct[p.k] / direct[p.k // 2], ("sequential Euler product", p.k))
    divisors = [p.e for p in grid]
    B = grid[-1].B
    need(all(B % e == 0 for e in divisors), ("common B", X))
    clean = [q for q in primes if X < q <= 2 * X
             and all((r * r - 1) % q and (r * r + 1) % q for r in primes if r <= 4 * X)]
    cells, true_cells = {}, {}
    true_events = {q for q in primes if 2 * X < q <= 4 * X}
    true_events.update(2 * q for q in primes if X < q <= 2 * X)
    true_events = sorted(true_events)
    for p in grid:
        for q in clean:
            want = int(p.k < 2 * q)
            need(p.V % q and (p.U % q == 0) == bool(want)
                 and (not want or (p.U % (q * q) == 0 and p.U % (q ** 3) != 0)),
                 ("clean separator", X, p.k, q))
        true_cell = bisect_right(true_events, p.k)
        need(true_cells.setdefault(p.C, true_cell) == true_cell, ("ratio recurred", X, p.k))
        cell = bisect_right(clean, p.k // 2)
        need(cells.setdefault(p.C, cell) == cell, ("same ratio crossed clean cut", X, p.k))
    need(len(true_cells) == 1 + len(true_events), ("event did not change state", X))
    pairs = shared = equal = 0
    largest_common = 1
    for a, b in combinations(grid, 2):
        if a.C == b.C:
            equal += 1
            continue
        ratio = b.C / a.C
        diff = abs(ratio.numerator - ratio.denominator)
        common = gcd(a.e, b.e)
        need(diff and diff % common == 0, ("pair divisibility after reduction", a.k, b.k))
        # Independent raw formula via the two switching intervals.
        left = primes[bisect_right(primes, a.k // 2):bisect_right(primes, b.k // 2)]
        right = primes[bisect_right(primes, a.k):bisect_right(primes, b.k)]
        n = prod(right) ** 2 * prod(map(f, left))
        d = prod(map(f, right)) * prod(left) ** 2
        need(n * ratio.denominator == d * ratio.numerator and diff <= max(n, d),
             ("boundary determinant", a.k, b.k))
        pairs += 1
        shared += common > 1
        largest_common = max(largest_common, common)
    # Check the finite valuation packing bound for overlapping divisor sets.
    packs = 0
    for start in range(len(grid) - 12):
        sample = divisors[start:start + 13:3]
        upper = B * prod(gcd(r, s) for r, s in combinations(sample, 2))
        need(upper % prod(sample) == 0, ("divisor packing", X, start))
        packs += 1
    return len(grid), len(cells), len(clean), pairs, equal, shared, largest_common, packs


def report():
    xs = (31, 100, 1000, 5000, 10000, 20000, 50000)
    primes = sieve(2 * max(xs))
    trial = [2] + primes
    facts = {p: factor(f(p), trial) for p in primes if p <= max(xs)}
    lines = ["Dyadic Euler smoothing: exact integer/rational replay",
             f"Distinct Euler products from all subsets of the first ten odd primes: {subset_injectivity(primes)}",
             f"CRT roots across odd q<=31, powers 1 and 2: {crt_checks()}",
             "x den_bits gcd_factors small medium transition large excess large_hits protected/odd_q<=isqrt(x) H_product_bits",
             "small/medium/transition/large are odd first-power products, excess is beyond first powers within factors."]
    for x in xs:
        p = point(2 * x, primes)
        fac, sm, mid, tr, la, exc, hit, protected, all_q, bits = point_checks(p, facts)
        lines.append(f"{x} {p.den.bit_length()} {fac} {sm} {mid} {tr} {la} {exc} {hit} {protected}/{all_q} {bits}")
    lines.append("Half-integer cutoff grids: X ticks ratios clean distinct_pairs equal_pairs nontrivial_pair_gcd max_pair_gcd packs")
    direct = [Fraction(1)]
    prime_set = set(primes)
    for n in range(1, 4 * 160 + 1):
        direct.append(direct[-1] * (Fraction(n * n, f(n)) if n in prime_set else 1))
    for X in (16, 32, 64, 96, 160):
        row = density_checks(X, primes, direct)
        lines.append(f"{X} " + " ".join(map(str, row)))
    # Sweep every distinct half-integer event in this range to catch finite moving-prime witnesses.
    large_example = medium_example = repeated_example = None
    digest = sha256()
    for k in range(10, 1401):
        p = point(k, primes)
        fac, sm, mid, tr, la, exc, *_ = point_checks(p, facts)
        if la != 1 and large_example is None:
            large_example = (k, la)
        if mid != 1 and medium_example is None:
            medium_example = (k, mid)
        if exc != 1 and repeated_example is None:
            repeated_example = (k, exc)
        digest.update(f"{k} {fac} {sm} {mid} {tr} {la} {exc}\n".encode("ascii"))
    need(large_example and medium_example, "no moving-prime witnesses in sweep")
    lines.append(f"Exact 2t=10..1400 decomposition SHA256: {digest.hexdigest()}")
    lines.append(f"First (2t, nontrivial product) in sweep: medium={medium_example}; large={large_example}; excess={repeated_example}")
    lines.append("PASS. Finite checks do not prove the asymptotic bounds.")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare output with certificate.txt")
    args = parser.parse_args()
    output = report()
    if args.check:
        saved = Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8")
        if saved != output:
            raise SystemExit("certificate.txt mismatch")
    print(output, end="")

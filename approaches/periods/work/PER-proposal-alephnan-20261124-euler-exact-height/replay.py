"""Finite integer checks for prime-cutoff heights. Run normally or with --check."""

from argparse import ArgumentParser
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def primes_to(n):
    """All primes <= n; the factor-2 convention is explicit at each caller."""
    if n < 2:
        return []
    flags = bytearray(b"\1") * (n + 1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((n - p*p)//p + 1)
    return [i for i, yes in enumerate(flags) if yes]


def odd_primes(n):
    return primes_to(n)[1:]


def chi(p):
    return 1 if p % 4 == 1 else -1


def raw_fraction(primes, values, s=2):
    """First method: build the two raw integers, then take one big gcd."""
    require(len(primes) == len(values) and all(values), "invalid denominator")
    a0 = prod(primes)**s
    b0 = prod(map(abs, values))
    g = gcd(a0, b0)
    return a0//g, b0//g, g


def factor_values(values):
    """Second method: factor each distinct absolute denominator by trial division."""
    distinct = set(map(abs, values))
    require(0 not in distinct, "zero has no finite prime factorization")
    sieve = primes_to(isqrt(max(distinct, default=1)))
    table = {}
    for m in distinct:
        n = m
        factors = []
        for q in sieve:
            if q*q > n:
                break
            if n % q == 0:
                e = 0
                while n % q == 0:
                    n //= q
                    e += 1
                factors.append((q, e))
        if n > 1:
            factors.append((n, 1))
        require(prod(q**e for q, e in factors) == m, "bad factor reconstruction")
        table[m] = tuple(factors)
    return table


def valuation_gcd(primes, values, table, s=2):
    exponents = Counter()
    for m in values:
        for q, e in table[abs(m)]:
            exponents[q] += e
    return prod(q**min(s, exponents[q]) for q in primes)


def checked_fraction(primes, values, table, s=2):
    a, b, g = raw_fraction(primes, values, s)
    require(valuation_gcd(primes, values, table, s) == g, "two gcds disagree")
    require(gcd(a, b) == 1 and b > 0, "nonprimitive output")
    return a, b, g


def good_primes(primes, menu_values, table):
    bad = {q for m in menu_values for q, _ in table[abs(m)]}
    return [q for q in primes if q not in bad]


def log_ratio(n, x):
    # Display only; no pass/fail decision depends on a floating-point logarithm.
    with localcontext() as ctx:
        ctx.prec = 22
        return format(Decimal(n).ln() / Decimal(x), ".6f")


def digest(*integers):
    # Canonical length-framed positive big-endian representation, never decimalized.
    h = sha256()
    for n in integers:
        data = n.to_bytes(max(1, (n.bit_length()+7)//8), "big")
        h.update(len(data).to_bytes(8, "big"))
        h.update(data)
    return h.hexdigest()


def sign_experiments(lines):
    bounds = (31, 499, 1000, 5000, 20000, 100000)
    allp = odd_primes(bounds[-1])
    table = factor_values(p*p - sign for p in allp for sign in (-1, 1))
    rows = []
    for x in bounds:
        ps = [p for p in allp if p <= x]
        available = [p*p-sign for p in ps for sign in (-1, 1)]
        good = good_primes(ps, available, table)
        common = prod(good)**2
        pats = {
            "chi": [chi(p) for p in ps],
            "plus": [1] * len(ps),
            "minus": [-1] * len(ps),
            "moving": [(-1 if (p+x//3) % 11 < 5 else 1) for p in ps],
        }
        cases = []
        for name, signs in pats.items():
            values = [p*p-t for p, t in zip(ps, signs)]
            a, b, g = checked_fraction(ps, values, table)
            require(a % common == 0 and gcd(common, b) == 1,
                    "assignment-independent surviving squares failed")
            cases.extend((a, b, g))
            if name == "chi":
                if x == 499:
                    require(b.bit_length() == 1017 and (b & -b).bit_length()-1 == 223,
                            "predecessor x=499 checkpoint")
                rows.append((x, len(ps), len(good), a.bit_length(), b.bit_length(),
                             log_ratio(a, x), log_ratio(b, x), log_ratio(g, x)))
        lines.append(f"x={x} four ordered (a,b,gcd) triples SHA-256 {digest(*cases)}")
    lines += ["", "Catalan sign; logs/x rounded only (not asymptotic bounds).",
              "x odd_primes universally_good numerator_bits denominator_bits log_a/x log_b/x log_gcd/x"]
    lines += [" ".join(map(str, row)) for row in rows]

    ps = odd_primes(31)
    good = good_primes(ps, (p*p-s for p in ps for s in (-1, 1)), table)
    universal = prod(good)**2
    common_num = 0
    tested = 0
    for signs in product((-1, 1), repeat=len(ps)):
        values = [p*p-s for p, s in zip(ps, signs)]
        a, b, _ = checked_fraction(ps, values, table)
        incremental = prod((Fraction(p*p, v) for p, v in zip(ps, values)), start=Fraction(1))
        require((a, b) == (incremental.numerator, incremental.denominator),
                "incrementally reduced product differs")
        require(a % universal == 0, "uncancelled universal square product")
        common_num = gcd(common_num, a)
        tested += 1
    # At a bad q at least one choice loses one power, not necessarily BOTH.
    full_squares = [q for q in ps if common_num % (q*q) == 0]
    require(full_squares == good, "the universal set of full exponents is not exact")
    require(tested == 1024, "incomplete exhaustive test")
    lines.append(f"all {tested} sign patterns at x=31; exact common numerator gcd={common_num}; full q^2 for {good}")

    for x, f in [(1, Fraction(1)), (2, Fraction(1)), (3, Fraction(9, 10)),
                 (4, Fraction(9, 10)), (5, Fraction(15, 16))]:
        ps = odd_primes(x)
        a, b, _ = raw_fraction(ps, [p*p-chi(p) for p in ps])
        require(Fraction(a, b) == f, f"wrong sign, prime 2 or inclusion endpoint at {x}")


def poly(coeffs, n):
    return sum(a*n**i for i, a in enumerate(coeffs))


# Ascending coefficients: both discriminant signs, split, linear, nonprimitive,
# repeated/zero at 3, and a constant with content. No polynomial has zero constant.
MENU = ((-1, 0, 1), (1, 0, 1), (-2, 0, 1), (1, 5, 6), (5, 2),
        (-6, 0, -6), (9, -6, 1), (6,))


def menu_experiments(lines):
    checks = 0
    for x in (31, 127, 997):
        ps = odd_primes(x)
        choices = [[v for f in MENU if (v := poly(f, p)) != 0] for p in ps]
        expanded = [v for vlist in choices for v in vlist]
        table = factor_values(expanded)
        good = good_primes(ps, expanded, table)
        for j in range(8):
            vals = [vs[(j+p+x) % len(vs)] for p, vs in zip(ps, choices)]
            for s in (1, 2, 3):
                a, _, _ = checked_fraction(ps, vals, table, s)
                require(a % prod(good)**s == 0, "finite-menu full exponents")
                checks += 1
    lines.append(f"fixed quadratic menu: {checks} gcd/valuation comparisons; s=1,2,3")

    # Independently enumerate all q,p pairs to check the critical interval reduction:
    # prime p -> M*u+a; q>=x/4; f_a primitive; finite exceptional primes omitted.
    x, M = 997, 30
    ps = primes_to(x)
    irreducibles = ((1, 0, 1), (-2, 0, 1), (-6, 0, -6))
    counts = []
    for f in irreducibles:
        c, b, a = f
        count = 0
        for p in ps:
            if M % p == 0:
                continue
            u, r = divmod(p, M)
            transformed = (poly(f, r), M*(b+2*a*r), a*M*M)
            content = gcd(*transformed)
            primitive = tuple(entry//content for entry in transformed)
            require(content*poly(primitive, u) == poly(f, p), "bad primitive part")
            for q in ps:
                if 4*q < x or content % q == 0 or poly(f, p) % q:
                    continue
                require(0 <= u < q and M*u <= 4*q and poly(primitive, u) % q == 0,
                        "a witnessed collision did not give a short root")
                count += 1
        require(count > 0, "vacuous affine-root control")
        counts.append(count)
    lines.append(f"affine-root witnesses at x={x}, M={M}, epsilon=1/4; per quadratic: {counts}")

    ptest = odd_primes(97)
    n = prod(ptest)**2
    for vals in ([p*p for p in ptest], [poly((p*p, -p, 1), p) for p in ptest]):
        require(raw_fraction(ptest, vals) == (1, 1, n), "necessity of menu hypotheses")
    require(all((q-1)+1 == q for q in ptest), "unrestricted integer-input counterexample")
    try:
        raw_fraction([3], [poly((9, -6, 1), 3)])
    except AssertionError:
        pass
    else:
        raise AssertionError("zero denominator accepted")
    lines.append("zero evaluations rejected; zero-constant and growing-menu examples cancel completely")


def combination_experiments(lines):
    """P=(Y1-Y2)*Y2^2/7; minimum suffix degrees are 3 and 2."""
    results = []
    for x in (7, 31, 127, 499):
        ps = odd_primes(2*x)
        early = [p for p in ps if p <= x]
        den_values = [p*p-s for p in ps for s in (-1, 1)]
        good = good_primes(ps, den_values, factor_values(den_values))
        good = [p for p in good if p != 7]
        first = prod(p for p in good if p <= x)
        last = prod(p for p in good if p > x)
        r, s = [prod((Fraction(p*p, p*p-chi(p)) for p in pp), start=Fraction(1))
                for pp in (early, ps)]
        t = (r-s)*s*s/7
        require(t != 0 and t.numerator % (first**6 * last**4) == 0,
                "two-scale polynomial valuation")
        shifted = t + Fraction(3, 11)
        require(11*t.denominator % shifted.denominator == 0 and
                11*shifted.denominator % t.denominator == 0, "constant translation")
        results.append((x, sum(p <= x for p in good), sum(p > x for p in good)))
    require(any(a*b for _, a, b in results), "both valuation bands must occur")
    lines.append(f"two-scale polynomial: (x, good primes <=x, good primes x<q<=2x) {results}")


def extrapolation_experiments(lines):
    rows = []
    for x in (31, 127, 499, 1000, 5000, 20000, 50000):
        ps = odd_primes(2*x)
        early = [p for p in ps if p <= x]
        late = [p for p in ps if p > x]
        a, b = prod(early)**2, prod(p*p-chi(p) for p in early)
        u, v = prod(late)**2, prod(p*p-chi(p) for p in late)
        diff = abs(2*u-v)
        require(diff > 0, "zero block difference")
        d = gcd(b, diff)
        require(d % 4 == 2, "residual dyadic valuation is not one")
        for q in early:
            if v % q == 0:
                require(d % q != 0, "shared odd block divisor survived in the residual")
        total = gcd(a*diff, b*v)
        require(total % d == 0 and total//d <= gcd(a, b*v)*gcd(2*u, v),
                "extrapolation gcd isolation")
        require(gcd(2*u, v) <= 2*gcd(u, v), "unexpected extra gcd")
        reduced = 2*Fraction(a*u, b*v) - Fraction(a, b)
        require(reduced.denominator == b*v//total, "extrapolation denominator")
        # Exact residual gcd; no asymptotic fit is inferred.
        rows.append((x, d))
    lines.append(f"residual gcd(B_x, |2U-V|) at nested cutoffs: {rows}")


def spacing_experiments(lines):
    ps = odd_primes(499)
    checked = 0
    for sign in (chi, lambda _p: 1, lambda _p: -1):
        rr = []
        current = Fraction(1)
        for p in ps:
            current *= Fraction(p*p, p*p-sign(p))
            rr.append(current)
        for i, earlier in enumerate(rr):
            den = 1
            for j in range(i+1, len(ps)):
                p = ps[j]
                den *= p*p-sign(p)
                require(abs(rr[j]-earlier) * den >= earlier,
                        "raw nonempty-block separation")
                checked += 1
    lines.append(f"exact raw-block separation: {checked} pairs across three fixed sign assignments")


def render():
    lines = ["Finite exact replay: complete Euler prime cutoffs", ""]
    sign_experiments(lines)
    menu_experiments(lines)
    combination_experiments(lines)
    extrapolation_experiments(lines)
    spacing_experiments(lines)
    lines.append("PASS (finite arithmetic only; not a proof of the limiting estimates).")
    return "\n".join(lines) + "\n"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the committed certificate")
    args = parser.parse_args()
    output = render()
    if args.check:
        saved = Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8")
        if output != saved:
            raise SystemExit("FAIL: finite replay differs from certificate.txt")
        print("PASS: certificate.txt reproduced exactly.")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()

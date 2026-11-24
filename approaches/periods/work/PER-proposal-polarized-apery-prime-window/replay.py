"""Exact finite checks for the moving-index Apéry prime window (stdlib only)."""

import argparse
import hashlib
import json
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def h(x):
    return 20*x*x - 8*x + 1


def coeffs(x):
    # q/D and B/D in Zudilin, math/0201024v3, (2)-(3).
    q = (((((3520*x + 5632)*x + 2064)*x - 384)*x - 156)*x + 16)*x + 7
    d = (2*x+1)**2*(2*x+2)**2*h(x)
    return F(q, d), F((2*x-1)**2*(2*x)**2*h(x+1), d)


def sequences(last):
    u = [F(1), F(7, 4)]
    v = [F(0), F(13, 8)]
    for n in range(1, last):
        a, b = coeffs(n)
        for w in (u, v):
            w.append(a*w[-1] + b*w[-2])
    return u, v


def casoratian(m):
    return F((-1)**m*h(m+1), 8*(2*m+1)**2*(m+1)**2)


def ord_int(x, p):
    require(x != 0, "valuation of zero needs the infinity convention")
    k = 0
    while x % p == 0:
        k, x = k+1, x//p
    return k


def vp(x, p):
    return ord_int(x.numerator, p) - ord_int(x.denominator, p) if x else float("inf")


def mod(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def primes(bound):
    return [p for p in range(2, bound+1) if all(p % d for d in range(2, isqrt(p)+1))]


def half_data(last):
    vals = [F(1)]
    factors = []
    prev = F(0)
    for j in range(last):
        x = F(2*j+1, 2)
        alpha, beta = coeffs(x)
        # Exclude the displayed recurrence denominator before cancellation.
        d = (2*x+1)**2*(2*x+2)**2*h(x)
        factors += [d.numerator, d.denominator]
        nxt = alpha*vals[-1] + beta*prev
        require(nxt > 0, ("half sequence sign", j+1))
        prev = vals[-1]
        vals.append(nxt)
        factors += [nxt.numerator, nxt.denominator]
    return vals, factors


def short(slope, n):
    if slope == "sqrt2-1":
        return isqrt(2*n*n)-n
    s, t = slope
    return s*n//t


def cap(slope, count):
    if slope == "sqrt2-1":
        require(count == 2, "irrational fixture uses the three-row window")
        return 5  # ceil(2/(sqrt(2)-1))
    s, t = slope
    return (count*t+s-1)//s


def value(poly, n, m, u, v):
    a, b, c = poly
    return a*u[n]*u[m] + F(b, 2)*(u[n]*v[m]+v[n]*u[m]) + c*v[n]*v[m]


def fixture(poly):
    # 8/9 < G < 1 follows from its alternating series. All test polynomials
    # have c>0 and derivative of one sign on this interval.
    a, b, c = poly
    require(c > 0 and gcd(gcd(a, b), c) == 1, ("fixture", poly))
    require((b+2*c*F(8, 9))*(b+2*c) >= 0, ("monotonic fixture", poly))
    f = lambda x: (c*x+b)*x+a
    return {"ascending": list(poly), "degree": 2, "height": max(map(abs, poly)),
            "l1": sum(map(abs, poly)), "P(G)_strict_interval": list(map(str, sorted([f(F(8, 9)), f(F(1))])))}


FIXED = [(-1, 1, 1), (1, 0, 1), (2, 3, 1)]


def check_family(slope, count, ps, u, v):
    lim = cap(slope, count)
    ts, factors = half_data(lim)
    name = slope if isinstance(slope, str) else f"{slope[0]}/{slope[1]}"
    skip = {"window_size": [], "half_reduction": [], "short_resultant": []}
    hist, fallbacks, tested, directions, ballots = {}, [], 0, 0, hashlib.sha256()
    for p in ps:
        n0, indices = (p+1)//2, []
        m = short(slope, n0)
        if p <= 13 or n0+lim >= p or 2*(m+count)-1 >= p:
            skip["window_size"].append(p)
            continue
        if any(f % p == 0 for f in factors):
            skip["half_reduction"].append(p)
            continue
        if count == 1:
            s, t = slope
            r = s*(p+1) % (2*t)
            x = F(s-r, 2*t)
            if 2*t % p == 0 or h(x+1).numerator % p == 0:
                skip["short_resultant"].append(p)
                continue
            require(mod(x, p) == m % p, ("residue class", p, name))
        for k in range(count+1):
            indices.append(next(i for i in range(lim+1) if short(slope, n0+i) == m+k))
        require(all(vp(z, p) >= 0 for i in range(count+1) for z in (u[m+i], v[m+i])),
                ("short integrality", p, name))
        gamma = mod(p*p*v[n0], p)
        require(gamma != 0 and gamma*mod(u[n0-1], p) % p == (-1)**(n0-1) % p,
                ("orientation", p))
        for j in range(lim+1):
            require(vp(v[n0+j], p) == -2 and mod(p*p*v[n0+j], p) == gamma*mod(ts[j], p) % p,
                    ("long half-window", p, j, name))
        k = next(k for k in range(count) if vp(casoratian(m+k), p) == 0)
        if k:
            fallbacks.append(p)
        i0, i1 = indices[k:k+2]
        rows = []
        for j in (i0, i1):
            n, ix = n0+j, short(slope, n0+j)
            # Actual coefficient columns: coordinates are d=b/2 and c. The
            # a column is already integral. Test the full congruence mod p^2.
            left, right = (mod(p*p*value(z, n, ix, u, v), p*p)
                           for z in ((0, 2, 0), (0, 0, 1)))
            scale = mod(p*p*v[n], p*p)
            require((left, right) == (scale*mod(u[ix], p*p) % (p*p),
                                      scale*mod(v[ix], p*p) % (p*p)), ("columns", p, n))
            rows.append((left, right))
        (l0, r0), (l1, r1) = rows
        det = (l0*r1-l1*r0) % (p*p)
        w = casoratian(m+k)
        signed = mod((p*p*v[n0+i0])*(p*p*v[n0+i1])*w, p*p)
        require(det == signed and det % p != 0, ("signed unit determinant", p, name))
        # Every nonzero direction of (d,c) modulo p, including infinity.
        for d, c in [(d, 1) for d in range(p)] + [(1, 0)]:
            require((l0*d+r0*c) % p or (l1*d+r1*c) % p, ("projective rank", p, d, c))
        for poly in FIXED:
            vals = [vp(value(poly, n0+j, short(slope, n0+j), u, v), p) for j in (i0, i1)]
            require(min(vals) == -2, ("fixed quadratic", poly, p, vals))
        for power in (1, 2):
            scale = p**power
            test = (1, 4*scale, scale)
            vals = [vp(value(test, n0+j, short(slope, n0+j), u, v), p) for j in (i0, i1)]
            require(min(vals) == -1 if power == 1 else min(vals) >= 0,
                    ("both coefficients lie in p or p^2", p, power, vals))
        hist[str(i1)] = hist.get(str(i1), 0)+1
        tested += 1
        directions += p+1
        ballots.update(f"{p}:{m}:{i0}:{i1}:{l0}:{r0}:{l1}:{r1}\n".encode())
    return {"slope": name, "short_rows_available": count+1, "max_offset": lim,
            "primes_tested": tested, "full_projective_directions": directions,
            "excluded_by_explicit_hypotheses": skip, "fallback_to_rows_2_and_3": fallbacks,
            "second_chosen_offset_counts": hist, "row_data_sha256": ballots.hexdigest()}


def crt_fixture(u, v):
    # A single fixed monic irreducible quadratic kills the very first long
    # pole at several primes, by design. Its constant coefficient is -1.
    selected = [29, 31, 41, 43, 59]
    d, period = 0, 1
    for p in selected:
        m = ((p+1)//2)//2
        require(vp(u[m], p) == 0, ("CRT needs u_m invertible", p, m))
        q = p*p
        target = mod(-v[m]/u[m], q)
        d += period*((target-d)*pow(period, -1, q) % q)
        period *= q
    require(d > 0, "nonsquare discriminant d^2+1 for d>0")
    poly = (-1, 2*d, 1)
    records = []
    for p in selected:
        n = (p+1)//2
        m = n//2
        j = next(j for j in (1, 2) if (n+j)//2 == m+1)
        first, second = value(poly, n, m, u, v), value(poly, n+j, m+1, u, v)
        vfirst, vsecond = vp(first, p), vp(second, p)
        require(mod(d*u[m]+v[m], p*p) == 0 and vfirst >= 0 and vsecond == -2,
                ("CRT cancellation", p, j))
        records.append({"p": p, "n0": n, "m0": m, "next_offset": j,
                        "first_valuation": vfirst, "next_valuation": vsecond})
    return {"polynomial": fixture(poly), "d": d, "modulus": period, "theta": "1/2",
            "first_cancellation_and_next_pole": records}


def shifted_control(u, v):
    # This coefficientwise polynomial multiplier hides all poles at the
    # first three offsets. It is a unit at each chosen later witness.
    out = []
    for p in (67, 71, 73, 79, 83, 89, 97):
        n0 = (p+1)//2
        m = (n0+3)//2
        endpoint = next(j for j in (4, 5) if (n0+j)//2 == m+1)
        raw, weighted = [], []
        for j in range(endpoint+1):
            n = n0+j
            y = value(FIXED[0], n, n//2, u, v)
            w = ((2*n-1)*(2*n-3)*(2*n-5))**2
            raw.append(vp(y, p))
            weighted.append(vp(w*y, p))
        require(raw[:3] == [-2]*3 and min(weighted[:3]) >= 0, ("hidden window", p))
        require(min(weighted[3], weighted[endpoint]) == -2, ("regular shifted window", p))
        out.append({"p": p, "raw": raw, "weighted": weighted})
    return {"theta": "1/2", "ascending_quadratic": list(FIXED[0]),
            "weight": "((2n-1)(2n-3)(2n-5))^2", "offsets_start_at": 0, "checks": out}


def quadratic_limit_control():
    # Not Catalan approximants: U_k=lambda^k+mu^k, V_k=U_{k+1}; lambda
    # and mu are the two roots of X^2-11X-1 and lambda*mu=-1.
    last = 100
    lucas = [2, 11]
    for _ in range(last):
        lucas.append(11*lucas[-1]+lucas[-2])
    u = [F(lucas[k], k+1) for k in range(last+1)]
    v = [F(lucas[k+1], k+1) for k in range(last+1)]
    poly = (-1, -11, 1)
    checks = 0
    for n in range(last+1):
        for m in range(n+1):
            got = 2*(n+1)*(m+1)*value(poly, n, m, u, v)
            require(got == -125*(-1)**m*lucas[n-m], ("quadratic limit oracle", n, m))
            checks += 1
    return {"max_n": last, "all_0_le_m_le_n": checks, "polynomial": fixture(poly),
            "expected_scaled_value": "-125*(-1)^m*(lambda^(n-m)+mu^(n-m))"}


def certificate():
    bound = 509
    u, v = sequences((bound+1)//2+6)
    for n in range(len(u)-1):
        require(u[n]*v[n+1]-u[n+1]*v[n] == casoratian(n), ("exact W", n))
    ps = [p for p in primes(bound) if p != 2]
    result = [check_family(slope, 1, ps, u, v) for slope in ((1, 2), (1, 3), (2, 3))]
    result += [check_family(slope, 2, ps, u, v) for slope in ((1, 2), (1, 3), (2, 3), "sqrt2-1")]
    ts, _ = half_data(6)
    return {"odd_primes_from_3_through": bound, "odd_prime_count": len(ps),
            "adjacent_determinants": len(u)-1, "half_sequence_first_seven": list(map(str, ts)),
            "fixed_polynomials": list(map(fixture, FIXED)), "families": result,
            "crt_control": crt_fixture(u, v), "shifted_control": shifted_control(u, v),
            "quadratic_limit_control": quadratic_limit_control()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print regenerated certificate")
    args = parser.parse_args()
    info = certificate()
    data = json.dumps(info, indent=2, ensure_ascii=True) + "\n"
    if args.emit:
        print(data, end="")
        return
    expected = Path(__file__).with_name("certificate.json").read_text(encoding="utf-8")
    if data != expected:
        raise SystemExit("FAIL: regenerated certificate differs")
    runs = info["families"]
    print(f"PASS: {info['adjacent_determinants']} exact adjacent determinants, "
          f"{sum(r['primes_tested'] for r in runs)} good window instances, "
          f"{sum(r['full_projective_directions'] for r in runs)} projective directions, "
          f"{len(info['crt_control']['first_cancellation_and_next_pole'])} tuned first-index cancellations, "
          f"{len(info['shifted_control']['checks'])} shifted-weight controls, "
          f"{info['quadratic_limit_control']['all_0_le_m_le_n']} quadratic-limit identities.")


if __name__ == "__main__":
    main()

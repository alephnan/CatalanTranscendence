"""Exact author-session replay for the second-pole triangle band; Python 3.10+."""
import argparse
import json
import re
import sys
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREV = HERE.with_name("PER-proposal-alephnan-20261122-triangle-hankel")
sys.path.insert(0, str(PREV))
from pencil import determinant, hankel, moment_pairs, primitive_polynomial

sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def primes(limit):
    return [p for p in range(2, limit + 1) if all(p % j for j in range(2, isqrt(p) + 1))]


def vpint(a, p):
    if not a:
        raise ValueError("valuation of zero requested")
    e = 0
    while a % p == 0:
        e += 1
        a //= p
    return e


def vp(f, p):
    return vpint(f.numerator, p) - vpint(f.denominator, p)


def mod(f, p):
    f = F(f)
    if f.denominator % p == 0:
        raise ArithmeticError(f"nonintegral coefficient modulo {p}")
    return f.numerator * pow(f.denominator, -1, p) % p


def chi(p):
    return (-1) ** ((p - 1) // 2)


def band(n, h, ps):
    return [p for p in ps if p >= 7 and h + n < p < min(2*h, 4*n)]


def rs_tau(n, h, p):
    r = p - h - n + 1
    return r, n-r, min(r, n+1-(p+3)//4)


def rising(x, m):
    return prod(x + j for j in range(m))


def beta(n, h):
    mass = F(comb(2*h, h), 4**h)
    return mass**n * prod(
        F(factorial(j)) * rising(F(2*h+1, 2), j) * rising(F(1, 2), j)
        / rising(h+1, n+j-1) for j in range(n)
    )


def determinant_fp(rows, p):
    """Pivoted modular Gaussian elimination on a general (not Hankel) matrix."""
    a = [row[:] for row in rows]
    det = 1
    for k in range(len(a)):
        j = next((j for j in range(k, len(a)) if a[j][k] % p), None)
        if j is None:
            return 0
        if j != k:
            a[k], a[j] = a[j], a[k]
            det = -det
        pivot = a[k][k] % p
        det = det * pivot % p
        inv = pow(pivot, -1, p)
        for i in range(k+1, len(a)):
            fac = a[i][k] * inv % p
            if fac:
                for j in range(k+1, len(a)):
                    a[i][j] = (a[i][j]-fac*a[k][j]) % p
    return det


def interpolate_fp(values, p):
    """Newton differences at 0,...,n; n<p. Return ascending monomial coefficients."""
    n = len(values)-1
    vals, falling, fac = values[:], [1], 1
    result = [0]*(n+1)
    for j in range(n+1):
        weight = vals[0] * pow(fac, -1, p) % p
        for i, t in enumerate(falling):
            result[i] = (result[i] + t*weight) % p
        falling = [(a-j*b) % p for a, b in zip([0]+falling, falling+[0])]
        vals = [(b-a) % p for a,b in zip(vals, vals[1:])]
        fac = fac*(j+1) % p
    return result


def multiplicity(coeff, root, p):
    """Synthetic division at root, until the first nonzero remainder."""
    mult = 0
    while len(coeff) > 1:
        q = [0]*(len(coeff)-1)
        q[-1] = coeff[-1]
        for j in range(len(q)-1, 0, -1):
            q[j-1] = (coeff[j] + root*q[j]) % p
        if (coeff[0] + root*q[0]) % p:
            break
        coeff = q
        mult += 1
    return mult


def dyadic(l, u):
    """Compact outward enclosure: [low,high]*2**exponent, no floating point."""
    require(0 < l <= u, "enclosure failed to certify positivity")
    e = l.numerator.bit_length() - l.denominator.bit_length() - 22
    unit = F(2)**e
    lo, hi = l // unit, -((-u)//unit)
    require(0 < lo and lo*unit <= l <= u <= hi*unit, "outward rounding")
    return {"low":lo, "high":hi, "exponent":e}


def pole_window(moments, ps):
    for ell in range(len(moments)-1):
        a,b = moments[ell]
        aa,bb = moments[ell+1]
        expected = F((16**ell)*factorial(2*ell)*factorial(ell)**2*(6*ell+5),
                     factorial(4*ell+3))
        require(a/b-aa/bb == expected, f"normalized increment {ell}")
    windows, terminal_evidence = [], []
    for p in ps:
        if p < 7:
            continue
        q, end = (p+1)//2, (3*p)//4
        vals = [mod(p*p*a/b, p) for a,b in moments[:p+1]]
        require(all(v == 0 for v in vals[:q]), f"early double pole {p}")
        require(all(v == (-chi(p)) % p for v in vals[q:end+1]), f"plateau {p}")
        # Deliberately not used as a hypothesis in any proof or assertion of the theorem.
        terminal_evidence.append([p, vals[p], mod(-F(5,6)*chi(p), p)])
        windows.append([p, q, end, vals[q]])
    return windows, terminal_evidence


def reduced_pencil(n, h, p, moments, B):
    r,s,tau = rs_tau(n,h,p)
    require(0 < r <= n and 0 < tau <= r and vp(B,p)==r, f"beta valuation {(n,h,p)}")
    const, linear = [], []
    for i in range(n):
        divisor = p if i < r else 1
        arow, brow = [], []
        for j in range(n):
            a,b = moments[h+i+j]
            arow.append(mod(p*p*a/divisor, p))
            brow.append(mod(b/divisor, p))
        const.append(arow)
        linear.append(brow)
    det_b = determinant_fp(linear, p)
    require(det_b == mod(B/(p**r),p) != 0, "leading unit after row division")
    # Reconstruct the WHOLE reduced determinant; no folded block formula is used.
    inv = pow(det_b,-1,p)
    vals = []
    for y in range(n+1):
        rows = [[(a+y*b)%p for a,b in zip(ar,br)] for ar,br in zip(const,linear)]
        vals.append(determinant_fp(rows,p)*inv % p)
    coeff = interpolate_fp(vals,p)
    require(coeff[-1] == 1, "monic reduction")
    mult = multiplicity(coeff, chi(p), p)
    require(mult >= tau, "plateau row factor")
    a_p,b_p = moments[p]
    terminal_root = -mod(p*p*a_p/b_p,p) % p
    terminal_mult = multiplicity(coeff,terminal_root,p)
    if s:
        if terminal_root == chi(p)%p:
            require(mult >= s+tau, "coinciding block factors")
        else:
            require(terminal_mult >= s, "terminal block factor")
    return coeff, [n,h,p,r,s,tau,mult]


def exact_polynomial(n, h, moments, bounds, reductions, ps):
    pairs = moments[h:h+2*n-1]
    coeff = primitive_polynomial(pairs,n)
    A = coeff[-1]
    require(len(coeff)==n+1 and A>0 and gcd(*coeff)==1, "primitive normalization")
    B = beta(n,h)
    require(determinant(hankel([b for _,b in pairs],n)) == B, "exact beta product")
    # Off the interpolation grid, use the permutation expansion through size four
    # and exact, division-based field elimination thereafter (not Bareiss).
    for x in [F(-3,2),F(1,3),F(7,5)]:
        rows = hankel([a+b*x for a,b in pairs],n)
        if n <= 4:
            from itertools import permutations
            val = sum((-1)**sum(s[i]>s[j] for i in range(n) for j in range(i+1,n))
                      * prod(row[j] for row,j in zip(rows,s)) for s in permutations(range(n)))
        else:
            val = F(1)
            for i in range(n):
                k = next((k for k in range(i,n) if rows[k][i]),None)
                if k is None:
                    val = F(0)
                    break
                if k!=i:
                    rows[k],rows[i]=rows[i],rows[k]
                    val = -val
                pivot = rows[i][i]
                val *= pivot
                for k in range(i+1,n):
                    f = rows[k][i]/pivot
                    for j in range(i+1,n):
                        rows[k][j] -= f*rows[i][j]
        require(val*A == B*sum(c*x**i for i,c in enumerate(coeff)), "off-grid evaluation")
    vlist = []
    for p in band(n,h,ps):
        r,s,tau = rs_tau(n,h,p)
        measured = vpint(A,p)
        red = [mod(F(c*p**(2*(n-j)),A),p) for j,c in enumerate(coeff)]
        require(red == reductions[n,h,p], "full primitive vs reduced rational determinant")
        require(measured >= 2*tau, "primitive prime exponent")
        vlist.append([p,2*tau,measured])
    l,u = polynomial_interval(coeff,bounds)
    norm = sum(abs(c) for c in coeff)
    return {"n":n, "h":h, "k":0, "degree":n, "coefficients_ascending":[str(c) for c in coeff],
            "leading":str(A), "height":str(max(abs(c) for c in coeff)), "l1":str(norm),
            "primitive_at_G":dyadic(l,u), "monic_at_G":dyadic(l/A,u/A),
            "quadratic_score":dyadic(l*norm,u*norm), "p_lowerBound_and_actual":vlist}


def rate_controls():
    """Exact integration on a rational mesh; certify the stated rounded threshold."""
    rows = []
    for a in (F(j,24) for j in range(24,73)):
        left, right = a+1, min(2*a,F(4))
        kink = 4*(a+2)/5
        pts = sorted({left, right, min(right,max(left,kink))})
        f = lambda x: min(x-a-1,1-x/4)
        # Twice the piecewise-linear integral, via endpoint trapezoids.
        area = sum(((b-c)*(f(b)+f(c)) for c,b in zip(pts,pts[1:])), F(0))
        expected = ((a-1)**2 if a <= F(4,3) else
                    (3-a)**2/5 - ((2-a)**2 if a <= 2 else 0))
        require(expected == area, "prime weight integral at "+str(a))
        rows.append([str(a),str(area)])
    # log(4) = 4 * atanh(1/3); upper bound majorizes the positive tail geometrically.
    x, terms = F(1,3), 32
    low = 4*sum(x**(2*j+1)/(2*j+1) for j in range(terms))
    high = low + 4*x**(2*terms+1)/((2*terms+1)*(1-x*x))
    left, right = F(21126055698,10**10), F(21126055699,10**10)
    rate = lambda a,l: 4+2*(3-a)**2/5-(1+a)*l
    require(rate(left,high)>0>rate(right,low), "critical slope bracket")
    require(F(2411169,10**7) < rate(F(2),high) <= rate(F(2),low) < F(2411170,10**7),
            "rate at slope two")
    return {"doubled_integrals":rows, "log4_series_terms":terms,
            "critical_slope_interval":[str(left),str(right)]}


def run():
    ps = primes(199)
    moments = moment_pairs(199)
    windows, terminals = pole_window(moments,ps)
    families = {(n,h) for n in range(1,13) for h in range(n,3*n+1)}
    families.update((n,h) for n in (16,20,24) for h in (5*n//4, 7*n//4,2*n,9*n//4))
    checked, reductions = [], {}
    for n,h in sorted(families):
        B = beta(n,h)
        for p in band(n,h,ps):
            coeff,record = reduced_pencil(n,h,p,moments,B)
            reductions[n,h,p] = coeff
            checked.append(record)
    terms, bits = 800, 768
    l,u = enclosure(terms)
    unit = F(1,2**bits)
    low,high = l//unit,-((-u)//unit)
    bounds = low*unit,high*unit
    exact = [(n,2*n) for n in range(1,8)] + [(5,7),(5,9),(6,13),(7,16),(8,17)]
    polys = [exact_polynomial(n,h,moments,bounds,reductions,ps) for n,h in exact]
    return {
        "G":{"enclosure_terms":terms,"dyadic_bits":bits,"low":str(low),"high":str(high)},
        "raw_normalized_increments_compared":len(moments)-1,
        "plateau_records_p_start_end_residue":windows,
        "terminal_test_only_p_actual_candidate":terminals,
        "tested_size_shift_pairs":len(families),
        "asymptotic_formula_controls":rate_controls(),
        "modular_records_n_h_p_r_s_tau_actual_multiplicity":checked,
        "primitive_polynomials":polys,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the saved certificate")
    args = parser.parse_args()
    data = run()
    payload = json.dumps(data, indent=2, ensure_ascii=True) + "\n"
    # Compact each small certificate row without joining huge polynomial coefficients.
    small = r'(?:-?\d{1,6}|"-?\d{1,12}(?:/\d{1,12})?")'
    pattern = r"\[\s*"+small+r"(?:,\s*"+small+r")+\s*\]"
    payload = re.sub(pattern, lambda m: "["+", ".join(re.findall(small,m[0]))+"]", payload)
    path = HERE/"certificate.json"
    if args.write:
        path.write_text(payload,encoding="utf-8")
    else:
        require(path.read_text(encoding="utf-8")==payload,"stored certificate differs")
    polys = data["primitive_polynomials"]
    terminal = data["terminal_test_only_p_actual_candidate"]
    print("PASS: 199 normalized increments;",len(terminal),"prime plateaux; terminal candidate matches",
          sum(v==w for _,v,w in terminal),"/",len(terminal),"(finite only).")
    print("PASS:",data["tested_size_shift_pairs"],"size/shift pairs;",
          len(data["modular_records_n_h_p_r_s_tau_actual_multiplicity"]),"whole reduced determinants.")
    print("PASS:",len(polys),"primitive polynomials;",3*len(polys),"off-grid determinant identities;",
          sum(len(row["p_lowerBound_and_actual"]) for row in polys),"primitive prime-exponent comparisons;",
          "all evaluations strictly positive.")
    print("PASS: 49 exact slope integrals; rigorous log(4) brackets for the growth rate and critical slope.")
    print("WROTE" if args.write else "MATCH", path.name)


if __name__ == "__main__":
    main()

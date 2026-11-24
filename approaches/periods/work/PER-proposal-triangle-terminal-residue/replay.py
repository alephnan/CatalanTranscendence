"""Exact replay for the terminal residue and the triangle obstruction (stdlib)."""

import argparse
import hashlib
import json
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.with_name("PER-proposal-alephnan-20261122-triangle-hankel")))
from pencil import determinant, hankel, moment_pairs, primitive_polynomial

sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def require(condition, context):
    if not condition:
        raise ArithmeticError(context)


def primes(limit):
    return [p for p in range(7, limit + 1)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def i_val(a, p):
    require(a != 0, "valuation at zero")
    e = 0
    while a % p == 0:
        e += 1
        a //= p
    return e


def f_val(v, p):
    return i_val(v.numerator, p) - i_val(v.denominator, p)


def residue(v, p):
    v = F(v)
    require(v.denominator % p != 0, "nonintegral rational coefficient")
    return v.numerator * pow(v.denominator, -1, p) % p


def update(digest, row):
    digest.update((json.dumps(row, separators=(",", ":")) + "\n").encode("ascii"))


def through_prime(p):
    """Three independent computations: stripped factors, reflection, and a Taylor ODE."""
    fac = [1] * (4 * p)
    for j in range(1, 4 * p):
        fac[j] = fac[j-1] * (j // p if j % p == 0 else j) % p
    n = (p-1) // 2
    eps = (-1)**n
    u = [0]
    sixteen_power = 1
    for j in range(p):
        v = (2*j)//p - (4*j+3)//p
        require(v >= -2, "factorial valuation")
        d = (sixteen_power * fac[2*j] * fac[j]**2 * (6*j+5)
             * pow(fac[4*j+3], -1, p)) % p if v == -2 else 0
        u.append((u[-1] - d) % p)
        sixteen_power = sixteen_power * 16 % p
    require(all(a == 0 for a in u[:n+1]), "early poles")
    require(all(a == -eps % p for a in u[n+1:3*p//4+1]), "first plateau")

    rem = 0
    for j in range(p//4+1):
        den = pow(16, j, p) * fac[2*j+1] * fac[j]**2 % p
        rem = (rem + (6*j+1)*fac[4*j]*pow(den,-1,p)) % p
    require(u[p] == (-eps - rem*pow(6,-1,p)) % p, "reflected sum")

    # If f=Q^(-1/2), then 2Qf'+Q'f=0. Avoid the proof's elliptic derivative.
    coef = [1]
    for j in range(1,n+1):
        prev2 = coef[j-2] if j >= 2 else 0
        coef.append((-(2*j-1)*coef[j-1]-(2*j-2)*prev2)*pow(2*j,-1,p) % p)
    target = (coef[n] + 4*sum((-1)**j * coef[n-1-2*j] for j in range((n+1)//2))) % p
    require(rem == -target % p and target == eps % p, "coefficient of R/sqrt(Q)")
    require(u[p] == -5*eps*pow(6,-1,p) % p, "terminal residue")
    return u, rem, target


def beta(n,h,k):
    def rf(x,m):
        return prod((x + j for j in range(m)), start=F(1))
    mass = rf(F(1,2),h) * rf(F(1,2),k) / factorial(h+k)
    return mass**n * prod(
        F(factorial(j)) * rf(F(2*h+1,2),j) * rf(F(2*k+1,2),j)
        / rf(h+k+1,n+j-1) for j in range(n)
    )


def direct_det(rows, p=None):
    """Gaussian elimination over Q or F_p. Not fraction-free elimination."""
    mat = [row[:] for row in rows]
    det = 1
    for j in range(len(mat)):
        pivot = next((i for i in range(j,len(mat)) if mat[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            mat[j],mat[pivot] = mat[pivot],mat[j]
            det = -det
        a = mat[j][j]
        det = det*a if p is None else det*a % p
        inv = 1/a if p is None else pow(a,-1,p)
        for i in range(j+1,len(mat)):
            fact = mat[i][j]*inv
            if p:
                fact %= p
            if not fact:
                continue
            for l in range(j+1,len(mat)):
                b = mat[i][l]-fact*mat[j][l]
                mat[i][l] = b if p is None else b % p
    return det


def interpolate(vals,p):
    vals = vals[:]
    coeff, falling, fac = [0]*len(vals), [1], 1
    for j in range(len(vals)):
        f = vals[0]*pow(fac,-1,p) % p
        for i,x in enumerate(falling):
            coeff[i] = (coeff[i]+f*x) % p
        fac = fac*(j+1) % p
        vals = [(b-a)%p for a,b in zip(vals,vals[1:])]
        falling = [(x-j*y)%p for x,y in zip([0]+falling,falling+[0])]
    return coeff


def multiplicity(coeff, root, p):
    k = 0
    while len(coeff) > 1:
        result = [0]*(len(coeff)-1)
        result[-1] = coeff[-1]
        for j in range(len(result)-1,0,-1):
            result[j-1] = (coeff[j]+root*result[j]) % p
        if (coeff[0]+root*result[0]) % p:
            break
        coeff = result
        k += 1
    return k


def weighted(moments,k):
    w = [(-1)**j*comb(k,j) for j in range(k+1)]
    # Exact rational alternating binomial differences; no prime-local reductions here.
    return [
        tuple(sum(w[j]*moments[m+j][i] for j in range(k+1)) for i in (0,1))
        for m in range(len(moments)-k)
    ]


def reduced_monic(n,h,k,p,pairs,B):
    d = h+k
    r = min(n,p-d-n+1)
    s = n-r
    tau = max(0,min(r,3*p//4-d-r+2))
    require(f_val(B,p) == r, "p-valuation of leading beta product")
    v0,v1 = [],[]
    for i in range(n):
        scale = p if i < r else 1
        v0.append([residue(p*p*pairs[i+j][0]/scale,p) for j in range(n)])
        v1.append([residue(pairs[i+j][1]/scale,p) for j in range(n)])
    lead = direct_det(v1,p)
    require(lead == residue(B/p**r,p) != 0, "unit leading determinant")
    inv = pow(lead,-1,p)
    vals = []
    # Full determinant at each point: the block factorization is not used to construct it.
    for y in range(n+1):
        rows = [[(a+y*b)%p for a,b in zip(row0,row1)] for row0,row1 in zip(v0,v1)]
        vals.append(direct_det(rows,p)*inv % p)
    coeff = interpolate(vals,p)
    eps = (-1)**((p-1)//2)
    mult1 = multiplicity(coeff,eps%p,p)
    mult2 = multiplicity(coeff,residue(F(5*eps,6),p),p)
    require(coeff[-1] == 1 and mult1 >= tau and mult2 >= s, "claimed prime factors")
    require(multiplicity(coeff,0,p) <= n-s-tau, "order at zero")
    return coeff, [r,s,tau,mult1,mult2]


def dyadic(lo,hi):
    require(0 < lo <= hi, "unresolved sign")
    e = lo.numerator.bit_length() - lo.denominator.bit_length() - 22
    place = F(2)**e
    first, last = lo//place, -((-hi)//place)
    require(0 < first and first*place <= lo <= hi <= last*place, "outward rounding")
    return {"lower":first,"upper":last,"exponent2":e}


def full_record(n,h,k,pairs,B,ps,bounds,previous):
    coeff = primitive_polynomial(pairs,n)
    A, norm = coeff[-1], sum(map(abs,coeff))
    require(len(coeff)==n+1 and A>0 and gcd(*coeff)==1, "primitive coefficients")
    require(determinant(hankel([b for _,b in pairs],n)) == B, "exact beta product")
    for x in (F(-3,2), F(1,3), F(7,5)):
        direct = direct_det(hankel([a+b*x for a,b in pairs],n))
        require(direct*A == B*sum(c*x**j for j,c in enumerate(coeff)), f"off-grid check {(n,h,k,x)}")
    checks = []
    for p in ps:
        if h+k+n < p < 2*h:
            reduced, data = previous[n,h,k,p]
            expect = [residue(F(c*p**(2*(n-j)),A),p) for j,c in enumerate(coeff)]
            r,s,tau,_,_ = data
            exponent = i_val(A,p)
            require(reduced==expect and exponent>=2*(s+tau), "full primitive coefficient check")
            if tau==n:
                require(exponent==2*n, "full plateau exact valuation")
            checks.append([p,r,s,tau,exponent])
    lo,hi = polynomial_interval(coeff,bounds)
    lower_gram = F(1,4**(n*(n-1+h))*2**n) * F(3,4)**(n*k) * beta(n,h,1)/B
    require(lo/A >= lower_gram, "same-family real lower bound")
    return {"n":n, "h":h, "k":k, "degree":n, "coefficients_ascending":[str(c) for c in coeff],
            "leading":str(A), "height":str(max(map(abs,coeff))), "l1":str(norm),
            "at_G_dyadic":dyadic(lo,hi), "monic_at_G_dyadic":dyadic(lo/A,hi/A),
            "score_dyadic":dyadic(norm*lo,norm*hi), "p_r_s_tau_actual_exponent":checks}


def marked_integral(f,lo,hi,*breaks):
    if hi<=lo:
        return F(0)
    nodes = sorted({lo,hi,*[x for x in breaks if lo<x<hi]})
    return sum((f(a)+f(b))*(b-a) for a,b in zip(nodes,nodes[1:]))  # Twice the integral.


def log_interval(x):
    z = (x-1)/(x+1)
    low = 2*sum(z**(2*j+1)/(2*j+1) for j in range(32))
    return low, low+2*z**65/(65*(1-z*z))


def rates_check():
    count = 0
    for a in (F(j,24) for j in range(193)):
        for b in (F(j,16) for j in range(21)):
            d = a+b
            lo,hi = d+1,min(2*a,d+2)
            w = max(0,min(1,a-b-1))
            area_t = marked_integral(lambda x:d+2-x,lo,hi)
            area_h = marked_integral(lambda x:min(1,3*x/4-d-1),
                                     max(d+2,4*(d+1)/3),2*a,4*(d+2)/3)
            u = a-2*b
            W = 0 if u<=2 else (u-2)**2/3 if u<=4 else 4*(u-3)/3
            require(area_t==2*w-w*w and area_h==W, "weighted prime strip areas")
            if not b:
                area_t0 = marked_integral(
                    lambda x:a+2-x+min(x-a-1,max(0,1-x/4)),
                    lo,hi,F(4),4*(a+2)/5)
                t0 = (0 if a<=1 else 2*(a-1) if a<=F(4,3) else
                      2*(a-1)-(6*a-8)**2/20 if a<=2 else
                      1+(3-a)**2/5 if a<=3 else 1)
                require(t0==area_t0,"unweighted terminal areas")
            count += 1
    L0,L1 = log_interval(F(4))
    require(F(138629,100000)<L0<=L1<F(138630,100000),"log 4 brackets")
    require(log_interval(F(3,2))[0]>F(2,5),"log 3/2 lower bound")
    require(log_interval(F(15,4))[0]>F(13,10),"log 15/4 lower bound")
    log_l = log_interval(F(21,4))[0]
    require(log_l>F(165822,100000),"log 21/4 lower bound")
    require(F(20,3)-6*L1+log_l>F(708,100000),"F(3) bound")
    require(max(abs(F(4,3)+F(1,7)-x) for x in (L0,L1))<F(9,100),"F'(3) bound")
    require(F(47,36)>F(13,10),"F'' bound")
    margin = F(708,100000)-F(9,100)**2/(2*F(13,10))
    require(margin>F(3,1000),"endpoint margin")
    require(min(4-3*L1+F(2,5),6-4*L1+F(2,5),6-5*L1+F(13,10))>F(3,1000),
            "other weighted margins")
    require(6-3*L1-3*L1**2/8>F(28,25),"C0 margin")
    require(4-2*L1>6-3*L0-3*L0**2/8,"C0 comparison")
    require(4-9*L0+8*log_interval(F(9,4))[1]<0,"balanced next-case gap")
    return {"finite_slope_mesh":count,"unweighted_slope_mesh":193,
            "series_terms":32,"weighted_rate_lower":"3/1000",
            "weighted_convexity_margin":str(margin),"sublinear_rate_floor":"28/25"}


def audit():
    raw = moment_pairs(199)
    ps = primes(1999)
    pole_digest = hashlib.sha256()
    raw_pairs, sample = 0,[]
    for p in ps:
        u, s, c = through_prime(p)
        update(pole_digest,[p,u,s,c])
        if p <= 199:
            for m,(a,b) in enumerate(raw[:p+1]):
                require(u[m]==residue(p*p*a/b,p),"original exact affine recurrence")
                raw_pairs += 1
        if p <= 29:
            sample.append([p,u[p],s,c])
    matrix_digest = hashlib.sha256()
    families = {(n,h,k) for n in range(1,13) for h in range(n,6*n+1)
                for k in (0,1,n//2,n,2*n)}
    configs = [(1,0,0),(2,4,1),(3,7,2),(3,18,3),(4,24,4),(4,12,2),
               (5,12,4),(5,17,1),(6,17,5),(6,29,4),(7,15,6),(8,24,8)]
    families.update(configs)
    by_weight = {k:weighted(raw,k) for k in {k for _,_,k in families}}
    full_examples = set(configs)
    previous = {}
    counters = dict(total=0, weighted=0, terminal=0, terminal_above_4n=0,
                    plateau=0, full_plateau=0, no_plateau=0)
    for n,h,k in sorted(families):
        cases = [p for p in ps if h+k+n<p<2*h]
        if not cases:
            continue
        pairs = by_weight[k][h:h+2*n-1]
        B=beta(n,h,k)
        for p in cases:
            coeff,data = reduced_monic(n,h,k,p,pairs,B)
            _,s,tau,_,_ = data
            for key,condition in [
                ("total", True), ("weighted",k>0), ("terminal", s>0),
                ("terminal_above_4n",s>0 and p>4*n), ("plateau",tau>0),
                ("full_plateau",tau==n), ("no_plateau",tau==0),
            ]:
                counters[key] += condition
            update(matrix_digest,[n,h,k,p,data,coeff])
            if (n,h,k) in full_examples:
                previous[n,h,k,p] = coeff,data
    bits,terms = 1024,1100
    lo,hi = enclosure(terms)
    unit = F(1,2**bits)
    m,l = lo//unit,-((-hi)//unit)
    bounds = m*unit,l*unit
    polys = [
        full_record(n,h,k,by_weight[k][h:h+2*n-1],beta(n,h,k),ps,bounds,previous)
        for n,h,k in configs
    ]
    require(counters["weighted"] and counters["terminal_above_4n"] and counters["full_plateau"],
            "representative modular cases")
    require(any(row[3] == poly["n"] for poly in polys for row in poly["p_r_s_tau_actual_exponent"]),
            "at least one exact primitive full-plateau case")
    return {
        "prime_limit":1999,"prime_count":len(ps),"affine_raw_value_checks":raw_pairs,
        "prime_record_sha256":pole_digest.hexdigest(),"p_terminal_reflected_taylor_examples":sample,
        "pencil_sizes_shifts":len(families),"modular_counters":counters,
        "pencil_record_sha256":matrix_digest.hexdigest(),"rate_checks":rates_check(),
        "G":{"terms":terms,"binary_bits":bits,"lower":str(m),"upper":str(l)},
        "primitive_polynomials":polys,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true",help="regenerate the saved exact certificate")
    args = parser.parse_args()
    data = audit()
    out = HERE/"certificate.json"
    payload = json.dumps(data,indent=2,ensure_ascii=True)+"\n"
    if args.write:
        out.write_text(payload,encoding="utf-8")
    else:
        require(out.read_text(encoding="utf-8")==payload,"saved certificate differs")
    count = data["modular_counters"]
    print(f"PASS: {data['prime_count']} primes through 1999, three exact residue routes; "
          f"{data['affine_raw_value_checks']} exact original affine checks.")
    print(f"PASS: {count['total']} whole reduced pencils ({count['weighted']} weighted), "
          f"{count['terminal']} terminal, {count['terminal_above_4n']} terminal above 4n, "
          f"{count['full_plateau']} full plateau.")
    polys = data["primitive_polynomials"]
    vals = sum(len(item["p_r_s_tau_actual_exponent"]) for item in polys)
    print(f"PASS: {len(polys)} primitive polynomials, {3*len(polys)} off-grid checks, "
          f"{vals} prime valuations, all evaluations at G strictly positive.")
    print(f"PASS: {data['rate_checks']['finite_slope_mesh']} exact area pairs, "
          "rational log margins including k/n=1.")
    print("WROTE" if args.write else "MATCH",out.name)


if __name__ == "__main__":
    main()

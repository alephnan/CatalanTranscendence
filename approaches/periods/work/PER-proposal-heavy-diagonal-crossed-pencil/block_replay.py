"""Exact arithmetic checks for the prime-block law and the new strips (stdlib)."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, isqrt
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval
from replay import curvature_gain, log_interval, rate


def primes(lo, hi):
    return [p for p in range(max(2, lo), hi+1)
            if all(p % i for i in range(2, isqrt(p)+1))]


@lru_cache(None)
def raw_exact(last):
    """Direct (unscaled) rational moments from L_m recurrence, predecessor (4)."""
    a, b = [Q(0)], [Q(1)]
    for m in range(1, last+1):
        factor = Q(2*m-1, 2*m)
        r = Q(2**(2*m-2)*factorial(2*m-2)**2*(6*m-1),
              factorial(4*m-3)*4*m*(4*m-1))
        a.append(factor*a[-1]-r)
        b.append(factor*b[-1])
    return a, b


def weighted(vals, n, h, k, mod=0):
    ws = [(-1)**j*comb(k,j) for j in range(k+1)]
    if mod:
        ws = [w%mod for w in ws]
    v = [sum(w*t for w,t in zip(ws, vals[m:m+k+1])) for m in range(h,h+2*n-1)]
    return [x%mod for x in v] if mod else v


def residue(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def scaled_raw(last, p):
    """Strip ALL prime factors from factorials. Direct, no digit reductions."""
    mod = p**2
    val, unit = [0], [1]
    for i in range(1, 4*last+4):
        v, x = 0, i
        while x%p == 0:
            v, x = v+1, x//p
        val.append(val[-1]+v)
        unit.append(unit[-1]*x%mod)
    const, slope, uvalues, u = [], [], [], 0
    pw4, pw16 = 1, 1
    for m in range(last+1):
        v = val[2*m]-2*val[m]
        b = pow(p,v,mod)*unit[2*m]*pow(pw4*unit[m]**2,-1,mod)%mod
        uvalues.append(u)
        const.append(u*b%mod)
        slope.append(b)
        v = 2+val[2*m]+2*val[m]-val[4*m+3]
        assert v >= 0
        delta = (pow(p,v,mod)*pw16*unit[2*m]*unit[m]**2
                 *(6*m+5)*pow(unit[4*m+3],-1,mod))%mod
        u = (u-delta)%mod
        pw4, pw16 = 4*pw4%mod, 16*pw16%mod
    return const, slope, uvalues


def check_block_law():
    count = end = 0
    qmax = 16
    aa,bb = raw_exact(qmax+1)
    for p in primes(73, 199):
        eps = (-1)**((p-1)//2)
        a,b,u = scaled_raw((qmax+1)*p, p)
        for q in range(qmax+1):
            assert (u[(q+1)*p]-u[q*p])%p == residue(
                eps*(aa[q+1]/bb[q+1]-aa[q]/bb[q]),p)
            end += 1
            for r in range(p):
                m = q*p+r
                w = (-1)**r*comb((p-1)//2,r)%p if r <= (p-1)//2 else 0
                assert b[m]%p == residue(bb[q],p)*w%p
                assert a[m]%p == residue(eps*aa[q],p)*w%p
                if r <= (p-1)//2:
                    assert u[m]%p == residue(eps*aa[q]/bb[q],p)
                count += 1
    print(f"PASS: {count} two-digit affine terms and {end} block increments "
          "(q=0..16, every prime 73..199, all second digits).")


def vfac(m,p):
    s = 0
    while m:
        m //= p
        s += m
    return s


def beta_ord(n,h,k,p):
    def half(x):
        return vfac(2*x,p)-vfac(x,p)
    d = h+k
    val = n*(half(h)+half(k)-vfac(d,p))
    for i in range(n):
        val += (vfac(i,p)+half(h+i)-half(h)+half(k+i)-half(k)
                -vfac(d+n+i-1,p)+vfac(d,p))
    return val


def det(rows, p=None):
    """Gaussian elimination over Q or F_p, with row pivots."""
    mat = [r.copy() for r in rows]
    res, n = 1,len(mat)
    for h in range(n):
        i = next((i for i in range(h,n) if mat[i][h]),None)
        if i is None:
            return 0
        if i != h:
            mat[h],mat[i] = mat[i],mat[h]
            res = -res
        unit = mat[h][h]
        res = res*unit
        inv = pow(unit,-1,p) if p else Q(1,unit)
        if p:
            res %= p
        for i in range(h+1,n):
            mult = mat[i][h]*inv
            if not mult:
                continue
            if p:
                mat[i][h+1:] = [(a-mult*b)%p for a,b in zip(mat[i][h+1:],mat[h][h+1:])]
            else:
                mat[i][h+1:] = [a-mult*b for a,b in zip(mat[i][h+1:],mat[h][h+1:])]
            mat[i][h] = 0
    return res


def interpolation(values,p=None):
    """Newton forward differences for nodes 0,1,...; ascending monomials."""
    layer = values[:]
    coeffs, basis = [0]*len(layer), [1]
    for i in range(len(values)):
        den = factorial(i)
        mul = layer[0]*(pow(den,-1,p) if p else Q(1,den))
        for j,w in enumerate(basis):
            coeffs[j] += w*mul
        layer = [b-a for a,b in zip(layer,layer[1:])]
        basis = [a-i*b for a,b in zip([0]+basis, basis+[0])]
        if p:
            layer = [x%p for x in layer]
            basis = [x%p for x in basis]
            coeffs = [x%p for x in coeffs]
    return coeffs


def mult_at(poly, root, p):
    """Order of (Y-root) by exact synthetic division; not matrix nullity."""
    k = 0
    while len(poly)>1:
        high = [poly[-1]]
        for x in reversed(poly[1:-1]):
            high.append((x+root*high[-1])%p)
        if (poly[0]+root*high[-1])%p:
            break
        k += 1
        poly = list(reversed(high))
    return k


def jpair(j):
    av,bv = raw_exact(2*j)
    a,b = (weighted(v,1,j,j)[0] for v in (av,bv))
    assert a < 0 and b == Q(comb(2*j,j),16**j)
    return a,b


def strip_case(n,h,k,j,p,whole):
    d = h+k
    r,s = 2*j*p-d-n+1,d+2*n-2*j*p-1
    assert 0<r<n and r+s==n and beta_ord(n,h,k,p)==r
    N,mod = (p-1)//2,p*p
    eps,e = (-1)**N,k+N-j*p
    ac,bc = jpair(j)
    c0,c1 = (residue((-1)**(k+j)*w,p) for w in (eps*ac,bc))
    # Finitely many fixed bad primes are not asserted good by the theorem.
    if c0==0:
        return False
    assert c1 and 0<=e<p
    aa,bb,_ = scaled_raw(d+2*n-2,p)
    a,b = (weighted(vals,n,h,k,mod) for vals in (aa,bb))
    for m,(v,w) in enumerate(zip(a,b),h):
        t = m+k-2*j*p
        f = (-1)**t*comb(e,t)%p if 0<=t<=e else 0
        assert v%p==f*c0%p and w%p==f*c1%p
    if whole:
        def rowdivide(v):
            return [[(v[i+l]//p if i<r else v[i+l])%p for l in range(n)]
                    for i in range(n)]
        ar,br = rowdivide(a),rowdivide(b)
        lead = det(br,p)
        assert lead
        inv = pow(lead,-1,p)
        def val(x):
            return inv*det([[(y+x*z)%p for y,z in zip(row,col)]
                             for row,col in zip(ar,br)],p)%p
        poly = interpolation([val(x) for x in range(n+1)],p)
        assert poly[-1]==1
        for x in [-1,n+1]:
            assert sum(v*pow(x,i,p) for i,v in enumerate(poly))%p==val(x)
        target = (-c0*pow(c1,-1,p))%p
        assert target and mult_at(poly,target,p)>=s and mult_at(poly,0,p)<=n-s
    return True


def check_strips():
    # Slopes 8, 15 and the j=8 strip at 16. Off-diagonal +/-1 perturbation
    # stresses the row bounds without assuming h=k in the local test.
    count = whole = bad = 0
    js = set()
    per = {}
    for a in (8,15,16):
        for n in range(5, 65 if a==16 else 33):
            for h,k in [(a*n,a*n),(a*n-1,a*n+1)]:
                d = h+k
                for j in ([8] if a==16 else range(1,a//2+1)):
                    for p in primes((d+n)//(2*j)+1,(d+2*n-2)//(2*j)):
                        if not (p>4*(2*j+1)+3 and
                                all((2*j-1)*p<2*v<2*j*p and
                                    2*(v+n)<(2*j+1)*p for v in (h,k))):
                            continue
                        full = n<=16 or ((a,j) not in per)
                        if strip_case(n,h,k,j,p,full):
                            count += 1
                            whole += int(full)
                            js.add(j)
                            per[a,j] = per.get((a,j),0)+1
                        else:
                            bad += 1
    assert js==set(range(1,9))
    print(f"PASS: {count} new-strip pencils, {whole} full monic polynomials "
          f"interpolated and tested at their forced nonzero root; "
          f"{bad} fixed-prime exceptions skipped (j=1..8).")


def bulk_checks():
    """The full, undivided pure-power pencil. Include superlinear/asymmetric shifts."""
    cases = [(n,8*n+d,8*n-d) for n in (17,19,24,30) for d in (0,3)]
    cases += [(n,n*n+2,n*n-2) for n in (12,18,21)]
    count = samples = 0
    for n,h,k in cases:
        for p in primes(max(132,2*(max(h,k)+n)//3+1),min(h,k)-1):
            assert beta_ord(n,h,k,p)==0
            raw_a,raw_b,_=scaled_raw(h+k+2*n-2,p)
            a,b=(weighted(v,n,h,k,p) for v in (raw_a,raw_b))
            root=(-1)**((p-1)//2)*131*pow(210,-1,p)%p
            assert root and all((u+root*v)%p==0 for u,v in zip(a,b))
            lead=det([[b[i+j] for j in range(n)] for i in range(n)],p)
            assert lead
            for y in (0,root,(root+1)%p):
                val=det([[(a[i+j]+y*b[i+j])%p for j in range(n)]
                         for i in range(n)],p)
                assert val==lead*pow(y-root,n,p)%p
                samples+=1
            count+=1
    # Outside p>131: root dies, and merely extrapolating 2n would be false.
    n,p,h,k=17,131,136,136
    raw_a,raw_b,_=scaled_raw(h+k+2*n-2,p)
    a,b=(weighted(v,n,h,k,p*p) for v in (raw_a,raw_b))
    assert all(v%p==0 for v in a) and beta_ord(n,h,k,p)==0
    const=det([[(a[i+j]//p)%p for j in range(n)] for i in range(n)],p)
    lead=det([[b[i+j]%p for j in range(n)] for i in range(n)],p)
    assert (const,lead,const*pow(lead,-1,p)%p)==(88,108,93)
    print(f"PASS: {count} pure-power bulk pencils, all entries and {samples} "
          "determinant evaluations; exact valuation 2n. Exceptional n=17,p=131 "
          "has v_131(A)=17, not 34.")


def polynomial_checks():
    """Two original rational pencils, including primitive content and a P(G) enclosure."""
    from math import gcd,lcm
    out = []
    for n,p in [(5,43),(6,53)]:
        h = k = 8*n
        av,bv = raw_exact(h+k+2*n-2)
        a,b = (weighted(v,n,h,k) for v in (av,bv))
        def val(x):
            return det([[a[i+j]+x*b[i+j] for j in range(n)] for i in range(n)])
        c = interpolation([val(x) for x in range(n+1)])
        m = [v/c[-1] for v in c]
        A = lcm(*(v.denominator for v in m))
        coeff = [int(v*A) for v in m]
        assert gcd(*coeff)==1 and coeff[-1]==A
        for x in (Q(-1), Q(1,3), Q(n+2)):
            assert sum(v*x**i for i,v in enumerate(c))==val(x)
        s = h+k+2*n-2*p-1
        x, vp = A, 0
        while x%p==0:
            x//=p
            vp+=1
        assert vp>=2*s
        # Enclose with interval Horner until the lower endpoint is positive.
        terms = 128
        while True:
            lo,hi = polynomial_interval(coeff,enclosure(terms))
            if lo>0:
                break
            terms *= 2
            assert terms<=2048
        # Outward-rounded powers of two, so the certificate is easy to audit
        # and includes rational positive bounds without enormous endpoints.
        def floor_log2(y):
            k = y.numerator.bit_length()-y.denominator.bit_length()
            return k - int(y<Q(2)**k)
        lo2,hi2 = floor_log2(lo),floor_log2(hi)+1
        assert 0<Q(2)**lo2<=lo<=hi<=Q(2)**hi2
        out.append(dict(n=n,h=h,k=k,p=p,forced_lower=2*s,exact_valuation=vp,
                        degree=n,ascending=coeff,height=max(map(abs,coeff)),
                        l1=sum(map(abs,coeff)),enclosure_terms=terms,
                        P_G_lower_power_of_two=lo2,P_G_upper_power_of_two=hi2))
    payload=json.dumps(out,indent=2)+"\n"
    if sys.argv[1:]==["--write-certificate"]:
        (HERE/"primitive-checks.json").write_text(payload,encoding="utf-8")
    assert (HERE/"primitive-checks.json").read_text(encoding="utf-8")==payload
    print("PASS: original Q pencils n=5,6; exact primitive polynomials, "
          "six off-grid comparisons, positive rational enclosures, "
          f"v_43(A)={out[0]['exact_valuation']}, v_53(A)={out[1]['exact_valuation']}.")


def jacobi_checks():
    """Integrate the squared Vandermonde exactly, without integration by parts.

    Symmetry reduces the two alternating sums to n! times a single one:
    fix the exponents of the first determinant to 0,1,...,n-1. The inserted
    functions S1, S2 and S1^2 are symmetric, so the same factor cancels.
    """
    from itertools import permutations
    from math import prod
    tests=0
    for n in range(1,5):
        for h in sorted({0,1,5,8*n}):
            weights=[Q(1)]
            for z in range(2*n+1):
                weights.append(weights[-1]*Q(2*h+2*z+1,2*(h+2+z)))
            total, t1, t2, t11=Q(0),Q(0),Q(0),Q(0)
            for perm in permutations(range(n)):
                parity=sum(perm[i]>perm[k] for k in range(n) for i in range(k))
                idx=[i+perm[i] for i in range(n)]
                term=(-1)**parity*prod(weights[u] for u in idx)
                f1=[weights[u+1]/weights[u] for u in idx]
                f2=[weights[u+2]/weights[u] for u in idx]
                total+=term
                t1+=term*sum(f1)
                t2+=term*sum(f2)
                t11+=term*(sum(f2)+2*sum(f1[i]*f1[k] for k in range(n) for i in range(k)))
            assert total>0
            m1,m2,m11=(val/total for val in (t1,t2,t11))
            assert m1==Q(n*(2*h+2*n-1),2*(h+2*n))
            assert (h+2*n)*(m1-m2)==m11+m1/2
            assert m11>=m1*m1
            tests+=1
    print(f"PASS: {tests} rational Jacobi integrals of S1, S2 and S1^2 "
          "match the two divergence identities (n=1..4).")


def check_rates():
    bounds=[]
    harm=Q(0)
    for j in range(8):
        if j:
            harm+=Q(1,j)
        low=rate(Q(2*j+1))[0]+harm
        bounds.append(low)
    lower = ['2.2384','2.4574','2.2330','1.8758','1.4567','1.0024','0.5255','0.03300328']
    assert all(v>Q(b) for v,b in zip(bounds,lower)) and min(bounds)>Q('0.03300328')
    h8=harm+Q(1,8)
    assert rate(Q(31,2))[0]+h8>Q('0.00021514')
    assert curvature_gain(Q(15))[0]>Q('0.02945230')
    assert (rate(Q(8))[0]+curvature_gain(Q(8))[0]+Q(25,12))>Q('1.81356239')
    # The main theorem: one bulk of slope two, no finite cutoff needed.
    log4_hi=log_interval(Q(4))[1]
    D=log_interval(Q(16,9))
    assert D[0]>0 and 4-log4_hi-2*D[1]>Q('1.4629')
    assert Q(4,3)-D[1]>Q('0.7579')
    assert rate(Q(8))[0]+curvature_gain(Q(8))[0]+Q(25,12)+8>Q('9.81356239')
    assert rate(Q(1))[0]-2>Q('0.2384') and rate(Q(2))[0]-Q(3,2)>Q('0.3392')
    assert 2*log_interval(Q(5,6))[0]+log_interval(Q(3,4))[0]+Q(2,3)>Q('0.0143')
    assert Q(2,3)-D[1]>Q('0.0913')
    assert rate(Q(8))[0]-2+curvature_gain(Q(8))[0]+Q(25,24)+4>Q('2.77189')
    print("PASS: primitive value alone: diagonal liminf >0.2384; "
          "slope eight >2.77189; superlinear nh rate >0.0913.")
    print("PASS: rational lower bounds: slope eight >9.81356239; every "
          "asymptotically diagonal sequence >1.4629 on n^2 scale; "
          "superlinear equivalent shifts >0.7579 on nh scale.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O; assertions are part of the replay.")
    jacobi_checks()
    check_block_law()
    check_strips()
    bulk_checks()
    polynomial_checks()
    check_rates()

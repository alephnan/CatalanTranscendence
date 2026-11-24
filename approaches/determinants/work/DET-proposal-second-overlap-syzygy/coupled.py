"""Reconstruct the coupled row from two 38 x 39 pencils, without a dense solve."""
import argparse
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "DET-proposal-alephnan-20261124-six-cell-graded-content"
sys.path.insert(0, str(OLD))
from geometry import CELLS
from lifts import coarse, upstream
from base_matrices import chebyshev_rows


@lru_cache(None)
def minors(cell, p):
    # Degree <= 38. Newton differences of the signed maximal minors recover
    # every coefficient. No numerical or rational reconstruction.
    a, ab = coarse(cell, p, 0), coarse(cell, p, 1)
    b = [[(z-x) % p for x,z in zip(ra,rf)] for ra,rf in zip(a,ab)]
    K = cell[0]
    def at(y):
        return [[(x+y*z) % p for x,z in zip(aa,bb)] for aa,bb in zip(a,b)]
    samples = [upstream.cofactors(at(y), p) for y in range(3,3+K)]
    cf, basis = [[0]*K for _ in range(K)], [1]
    for j in range(K):
        for i,h in enumerate(basis):
            cf[i] = [(x+h*y) % p for x,y in zip(cf[i],samples[0])]
        samples = [[(z-x) % p for x,z in zip(a0,a1)] for a0,a1 in zip(samples,samples[1:])]
        if j+1 < K:
            basis = [((lhs-(3+j)*rhs)*pow(j+1,-1,p))%p
                     for lhs,rhs in zip([0]+basis,basis+[0])]
    while cf and not any(cf[-1]):
        cf.pop()
    assert cf
    for i in range(len(cf)+1):
        x = cf[i] if i<len(cf) else [0]*K
        z = cf[i-1] if i else [0]*K
        assert all((sum(v*h for v,h in zip(x,aa))+sum(v*h for v,h in zip(z,bb))) % p == 0
                   for aa,bb in zip(a,b))
    assert evaluate(cf,2,p) == upstream.cofactors(at(2),p)
    return cf


def evaluate(cf, y, p):
    return [sum(pow(y,i,p)*x for i,x in enumerate(col))%p for col in zip(*cf)]


def coordinates(C,M,exponent,p):
    """Write x^exponent in the basis 2 x^(C-1) U_(t-1)(1/x), t=1..M."""
    assert 1 <= M and C-M <= exponent < C
    target = [0]*M
    target[C-1-exponent] = 1
    u = chebyshev_rows(M-1,2)
    gamma = [0]*M
    for k in range(M-1,-1,-1):
        gamma[k] = target[k]*pow(2*u[k][-1],-1,p)%p
        for j,z in enumerate(u[k]):
            target[j] = (target[j]-2*gamma[k]*z)%p
    assert not any(target)
    assert sum(2*(k+1)*v for k,v in enumerate(gamma))%p == 1
    return gamma


def coupled(N,p):
    """Finite r=1 instance. Return ascending coefficient rows in original order."""
    n, g, C = 58*N,5*N,75*N
    assert 3*N-2*p == 1 and 70*N < 47*p
    M = 5*N-3*p + 1
    # Ordered cell (49,6) first, (50,7) second.
    w = [minors(CELLS[j],p) for j in (3,2)]
    s = [[sum(coeff)%p for coeff in v] for v in w]
    val2 = [sum(pow(2,i,p)*x for i,x in enumerate(z))%p for z in s]
    assert all(val2)
    L = 70*N-46*p
    gamma = [coordinates(C+1,M,e,p) for e in (49*p+L,50*p)]
    kmax = len(w[0])+len(w[1])-2
    uc = [[0]*(n+2) for _ in range(kmax+1)]
    for cell, sign in enumerate((1,-1)):
        for k in range(-3,36):
            # Product of one cofactor vector with the sum of the OTHER vector.
            wt = [0]*(kmax+1)
            for i, row in enumerate(w[cell]):
                for j,h in enumerate(s[1-cell]):
                    wt[i+j] = (wt[i+j]+sign*row[k+3]*h)%p
            ctr = g+1+k*p  # new row range: m = -g-1 .. 53N
            for t,gt in enumerate(gamma[cell],1):
                if not gt:
                    continue
                for i,h in enumerate(wt):
                    uc[i][ctr+t] = (uc[i][ctr+t]+h*gt)%p
                    uc[i][ctr-t] = (uc[i][ctr-t]-h*gt)%p
    v = []
    for row in uc:
        assert sum(row)%p == sum(j*x for j,x in enumerate(row))%p == 0
        # 2*z*U(z) = (z-1)^2*V(z), with original and extended offsets.
        b2=b1=0
        vals=[]
        for h in row:
            b2,b1=b1,(2*h+2*b1-b2)%p
            vals.append(b1)
        assert vals[-2:] == [0,0]
        vec=vals[:-2]
        ex=[0,0]+vec+[0,0]
        assert all((ex[i+2]-2*ex[i+1]+ex[i]-2*h)%p==0 for i,h in enumerate(row))
        v.append(vec)
    assert len(v)==71 and any(v[-1]) and any(v[0])
    centers=[g+k*p for k in range(-3,36)]
    # The center functional vanishes on ALL separated anti-pair templates.
    v2=evaluate(v,2,p)
    first=next((j for j in centers if v2[j]),None)
    assert first is not None
    half=(p-1)//2
    for row in v:
        for ctr in centers:
            for t in range(1,min(half,ctr,n-1-ctr)+1):
                assert (row[ctr-t]+row[ctr+t]-2*row[ctr])%p == 0
    def sh(cf):
        return sha256(b''.join(map(bytes,cf))).hexdigest()
    info=dict(index=N,prime=p,coarse_degrees=list(map(lambda x:len(x)-1,w)),
              sums_at_2=val2,coarse_sha256=[sh(x) for x in w],extended_halfwidth=M,
              unfiltered_widths=[p-L,3],degrees_after_coupling=len(v)-1,
              smallest_nonzero_center_at_2=[first,v2[first]],
              row_coefficients_sha256=sh(v),extended_second_difference_sha256=sh(uc))
    return v,info


def outputs():
    return [coupled(N,p)[1] for N,p in ((101,151),(109,163))]


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Certificate checks require Python without -O.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit",action="store_true")
    args=parser.parse_args()
    got=outputs()
    if args.emit:
        print(json.dumps(got,indent=2))
    else:
        assert got==json.loads((HERE/"coupled.json").read_text(encoding="utf-8"))
        print("Matched both explicit cofactor products and integrated degree-70 rows.")

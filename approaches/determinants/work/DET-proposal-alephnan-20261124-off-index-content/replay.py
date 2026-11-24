"""Verify a first-layer content gain for Litsey's off-index prime window.

Default: exact rational source control; fixed coarse systems; explicit lifts of
kernel subspaces tested against every column of three actual-design matrices.
--full also does a slower, dense full-rank control at (79,83).
"""
import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import comb, isqrt
from pathlib import Path

from digits import DESIGN, packed_rows, rank_det, residue
from direct import spot_checks
from base_matrices import base_matrix, chebyshev_rows, determinant_mod, rational_moments

HERE = Path(__file__).resolve().parent


def check(condition, why):
    if not condition:
        raise ArithmeticError(why)


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p)+1))


def kernel(rows, mod, width=None):
    """Right nullspace by row reduction in the prime field."""
    cols = len(rows[0]) if rows else width
    rows = [[a % mod for a in row] for row in rows]
    pivots = []
    for k in range(cols):
        r = len(pivots)
        v = next((i for i in range(r,len(rows)) if rows[i][k]),None)
        if v is None:
            continue
        rows[r],rows[v] = rows[v],rows[r]
        inv = pow(rows[r][k],-1,mod)
        rows[r] = [x*inv % mod for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][k]:
                c = rows[i][k]
                rows[i] = [(a-c*b)%mod for a,b in zip(rows[i],rows[r])]
        pivots.append(k)
    basis = []
    for j in range(cols):
        if j in pivots:
            continue
        v = [int(k==j) for k in range(cols)]
        for i,k in enumerate(pivots):
            v[k] = -rows[i][j] % mod
        basis.append(v)
    return basis


def profile_matrices():
    """The exact 38-by-39 matrix; column k uses offset k about g."""
    # u is between 14 and 52 and J+v is between 6 and 45.
    M,Z = rational_moments(53)
    T,U = chebyshev_rows(35,1),chebyshev_rows(34,2)
    rows = [[] for _ in range(38)]
    slopes = [[] for _ in range(38)]
    def arc(i):
        return F(comb(i,i//2),2**i) if i>=0 and i%2==0 else F(0)
    for k in range(-3,36):
        # Coefficients at coarse index u, including Y^49(1-Y)^2.
        A,B = {},{}
        for v,w in enumerate((1,-2,1)):
            for d,c in enumerate(T[abs(k)]):
                B[49+v-d] = B.get(49+v-d,0)+w*c
            if k:
                sgn = 1 if k>0 else -1
                for d,c in enumerate(U[abs(k)-1]):
                    for shift,weight in ((-1,1),(1,-1)):
                        u = 49+v-d+shift
                        A[u] = A.get(u,0)+sgn*w*c*weight
        for j,J in enumerate(range(6,44)):
            f = sum(weight * (sum(c*M[u-1][J+v] for u,c in A.items())
                              - F(3,2)*sum(c*Z[u][J+v] for u,c in B.items()))
                    for v,weight in enumerate((1,-2,1)))
            ff = sum(w*sum(c*arc(u-J-v-1) for u,c in A.items())
                     for v,w in enumerate((1,-2,1)))
            rows[j].append(f)
            slopes[j].append(4*ff) # reflection sign supplied in characteristic ell
    return rows,slopes


def specialized(coarse, ell, y):
    A,B = coarse
    t = (-1)**((ell-1)//2)*y
    return [[(residue(a,ell)+t*residue(b,ell))%ell for a,b in zip(r,s)]
            for r,s in zip(A,B)]


def cofactors(rows,ell):
    """Signed maximal minors of m by m+1 at one field argument."""
    m=len(rows)
    a=[row.copy() for row in rows]
    piv=[]
    det=1
    for j in range(m+1):
        i=len(piv)
        if i==m:
            break
        v=next((t for t in range(i,m) if a[t][j]),None)
        if v is None:
            continue
        if v!=i:
            a[i],a[v]=a[v],a[i]
            det=-det
        val=a[i][j]
        det=det*val%ell
        inv=pow(val,-1,ell)
        a[i]=[x*inv%ell for x in a[i]]
        for k in range(m):
            if k!=i and a[k][j]:
                c=a[k][j]
                a[k]=[(x-c*z)%ell for x,z in zip(a[k],a[i])]
        piv.append(j)
    x=[0]*(m+1)
    if len(piv)==m:
        free=next(t for t in range(m+1) if t not in piv)
        x[free]=((-1)**free*det)%ell
        for i,j in enumerate(piv):
            x[j]=-a[i][free]*x[free]%ell
    return x


def profile_control(coarse,ell):
    """Interpolate all 39 maximal minors, then check the polynomial identity."""
    a=specialized(coarse,ell,0)
    ab=specialized(coarse,ell,1)
    b=[[(v-u)%ell for v,u in zip(s,r)] for s,r in zip(ab,a)]
    at=[cofactors([[(u+t*v)%ell for u,v in zip(r,s)] for r,s in zip(a,b)],ell)
        for t in range(39)]
    pol=[[0]*39 for _ in range(39)]
    basis=[1]
    for k in range(39):
        for i,c in enumerate(basis):
            for j in range(39):
                pol[i][j]=(pol[i][j]+c*at[0][j])%ell
        at=[[(v-u)%ell for u,v in zip(r,s)] for r,s in zip(at,at[1:])]
        if k<38:
            inv=pow(k+1,-1,ell)
            basis=[(u-k*v)*inv%ell for u,v in zip([0]+basis,basis+[0])]
    zero=[0]*39
    for i in range(40):
        x=pol[i] if i<39 else zero
        z=pol[i-1] if i else zero
        for r,s in zip(a,b):
            check((sum(v*w for v,w in zip(r,x))+sum(v*w for v,w in zip(s,z)))%ell==0,
                  "coefficient of coarse matrix times polynomial profile")
    degree=max(i for i,row in enumerate(pol) if any(row))
    sample=41
    trial=[sum(row[j]*pow(sample,i,ell) for i,row in enumerate(pol))%ell for j in range(39)]
    plain=cofactors([[(u+sample*v)%ell for u,v in zip(r,s)] for r,s in zip(a,b)],ell)
    check(trial==plain and any(trial),"held-out cofactor interpolation")
    return {"prime":ell,"profile_degree":degree,"coefficient_identities_checked":40*38,
            "coefficient_bytes_sha256":sha256(bytes(x for row in pol for x in row)).hexdigest()}


def geometry(N, ell):
    check(prime(ell) and 78*N<ell*ell and ell>53, "digit hypotheses")
    check(F(73,49)*N < ell < F(59,39)*N, "window")
    n,g,C,L,b,h,q = (t*N for t in (58,5,75,70,9,3,3))
    if 2*ell<=3*N:
        M = 5*N-3*ell
        low,high = 70*N-46*ell,ell
    else:
        M = 53*N-35*ell-1
        low,high = 22*N-14*ell+1,78*N-51*ell
    hr, qr = h-2*ell,q-2*ell
    W = high-low-max(hr,0)
    gain = max(0,W-max(-qr,0))
    check(g-3*ell-M >= 0 and g+35*ell+M < n and 2*M<ell, "disjoint row pairs")
    check(0<=low<=high<=ell, "fine cell")
    check(49*ell+low>=C-M and 49*ell+high-hr<=C, "template interval")
    check(5*ell+high<=b and 44*ell+low>=L-2*ell, "38 coarse columns suffice")
    expected = 49*ell-73*N if 2*ell<=3*N else 59*N-39*ell-1
    check(gain==max(0,expected), "integer tent")
    return M,low,W,gain


def weights(N, ell, M, low, i):
    """Recover a chosen monomial template in the reversed 2U_{t-1} basis."""
    extra = max(0,2*ell-3*N)
    exponent = 49*ell+low+i
    target = [0]*M
    for j in range(extra+1):
        d = 75*N-1-exponent-j
        check(0<=d<M, "target inverse-degree support")
        target[d] = (-1)**j*comb(extra,j) % ell
    U = chebyshev_rows(max(1,M-1),2)
    gamma = [0]*M
    for deg in range(M-1,-1,-1):
        z = target[deg]*pow(2*U[deg][-1],-1,ell)%ell
        gamma[deg] = z
        for j,a in enumerate(U[deg]):
            target[j] = (target[j]-2*z*a)%ell
    check(not any(target), "Chebyshev basis inversion")
    return gamma


def packed_lincomb(row_by_id, pairs, lanes):
    out = 0
    for i,c in pairs:
        if c:
            out = lanes.reduce(out + (c % lanes.ell)*row_by_id[i])
    return out


def pilot(N,ell,y,coarse):
    M,low,W,gain = geometry(N,ell)
    small = specialized(coarse,ell,y)
    profiles = kernel(small,ell)
    check(profiles and len(profiles[0])==39,"nonzero 39-component profile")
    profile = profiles[0]
    check(all(sum(x*y for x,y in zip(profile,row))%ell==0 for row in small),
          "independent residual check on profile")
    rows,lanes = packed_rows(N,ell,y)
    n = 58*N
    digest = sha256()
    for row in rows:
        digest.update(row.to_bytes(n*(lanes.width//8),"little"))
    images = []
    for i in range(W):
        gamma = weights(N,ell,M,low,i)
        pairs = []
        for k,x in enumerate(profile,-3):
            for t,val in enumerate(gamma,1):
                if x and val:
                    pairs.extend(((5*N+k*ell+t,x*val),(5*N+k*ell-t,-x*val)))
        images.append(packed_lincomb(rows,pairs,lanes))
    # Relate the first e entries to ALL columns, not just to the coarse cells.
    e = max(0,2*ell-3*N)
    initial = [[(row>>(lanes.width*j))&lanes.digit for row in images] for j in range(e)]
    lifted = kernel(initial,ell,W)
    for v in lifted:
        check(packed_lincomb(images,enumerate(v),lanes)==0, "nonzero full-column residual")
    check(len(lifted)>=gain,"certified subspace dimension")
    return {
        "index_N":N,"off_index_prime":ell,"specialization_y":y,"original_shape":[n,n],
        "original_rows_sha256":digest.hexdigest(),"bytes_per_residue_lane":lanes.width//8,
        "literal_boundary_spots_row_col_residue":spot_checks(N,ell,y,rows,lanes),
        "coarse_profile_nullity":len(profiles),"selected_modular_profile":profile,
        "maximum_offset_M":M,"first_fine_residue":low,"template_dimension":W,
        "additional_initial_conditions":e,"dimension_after_conditions":len(lifted),
        "predicted_corank_lower_bound":gain,"full_columns_checked_per_kernel_vector":n,
        "total_content_valuation_lower_bound":factorial_order(53*N,ell)+gain,
    }


def factorial_order(d,ell):
    v=0
    while d:
        d//=ell
        v+=d
    return v


def entry_controls():
    left = base_matrix()[:58]
    result = {}
    for ell in (11,13,17,19):
        direct = [[residue(ell**2*x,ell) for x in row] for row in left]
        packed,lanes = packed_rows(1,ell)
        check([lanes.unpack(v,58) for v in packed]==direct,"every literal rational entry")
        rk,det = rank_det(packed,lanes)
        check(det==determinant_mod(direct,ell),"separate scalar determinant")
        check(rk==58-len(kernel(direct,ell)),"separate scalar rank")
        result[str(ell)] = {"rank":rk,"determinant_mod_prime":det}
    return result


def full_control(N,ell):
    rows,lanes = packed_rows(N,ell)
    rk,det = rank_det(rows,lanes)
    check(rk==58*N and det!=0,"full-rank negative control")
    return {"index_N":N,"off_index_prime":ell,"matrix_size":rk,"residue_determinant":det,
            "exact_content_valuation":factorial_order(53*N,ell)}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--emit",action="store_true",help="print the main certificate")
    p.add_argument("--full",action="store_true",help="also redo the slower 4582-row rank control")
    arg=p.parse_args()
    coarse=profile_matrices()
    area=(F(3,2)-F(73,49))/4+(F(59,39)-F(3,2))/4
    check(area==F(11,1911),"two exact triangle areas")
    geometry_cases=0
    for N in range(39,401):
        for ell in range(73*N//49+1,(59*N+38)//39):
            if prime(ell) and ell>53 and 78*N<ell*ell:
                geometry(N,ell)
                geometry_cases+=1
    data={"design":DESIGN,"left_ratio":"73/49","peak_ratio":"3/2","right_ratio":"59/39",
          "peak":"1/2","integral":str(area),"geometry_cases_N_39_through_400":geometry_cases,
          "all_58_by_58_rational_entry_controls":entry_controls(),
          "polynomial_profile_controls":[profile_control(coarse,ell) for ell in (71,79,151)],
          "actual_design_pilots":[pilot(N,ell,y,coarse) for N,ell,y in ((47,71,0),(47,71,1),(53,79,-1),(101,151,2))],
          "smaller_full_rank_control":full_control(23,43)}
    txt=json.dumps(data,indent=2)+"\n"
    if arg.emit:
        print(txt,end="")
    else:
        check(txt==(HERE/"certificate.json").read_text(encoding="utf8"),"certificate mismatch")
        print("Matched all rational entries, four full-column kernel checks, exact area and negative control.")
    if arg.full:
        ctrl=full_control(79,83)
        check(ctrl==json.loads((HERE/"full-control.json").read_text()),"large control mismatch")
        print("Matched full-rank determinant modulo 83 at index 79.")
if __name__=="__main__":
    main()

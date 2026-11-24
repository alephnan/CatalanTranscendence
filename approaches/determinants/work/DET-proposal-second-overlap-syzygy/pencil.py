"""Exact rank, full coefficient identities, and compressed block-Krylov test."""
import argparse
from hashlib import sha256
import json
import sys

import numpy as np

from coupled import HERE, OLD, CELLS, coordinates, coupled, evaluate, minors
from base_matrices import determinant_mod
from lifts import sample

# Separate interpreter-local instance: specialize only the two finite-field
# parameters in the pinned predecessor. Do not write any predecessor files.
import importlib.util
spec = importlib.util.spec_from_file_location("second_overlap_field", OLD/"field.py")
field = importlib.util.module_from_spec(spec)
spec.loader.exec_module(field)

P, N, SIZE, R, Q, DEG = 163, 109, 6322, 6289, 33, 70


def digest(a,dtype="u1"):
    return sha256(a.astype(dtype).tobytes(order="C")).hexdigest()


def parity(perm):
    idx=np.arange(len(perm))
    live=np.ones(len(perm),dtype=bool)
    cycles=0
    for i in idx:
        if live[i]:
            cycles+=1
            j=i
            while live[j]:
                live[j]=False
                j=perm[j]
    return (-1)**(len(perm)-cycles)


def original_test(w,a,e,p):
    ca=(w@a)%p
    ce=(w@e)%p
    return not (np.any(ca[0]) or np.any(ce[-1]) or np.any((ca[1:]+ce[:-1])%p))


def separated_test(N,p,a,e,w):
    """Multiply every coefficient of every separated row by the original pencil."""
    n=58*N
    ad,ed=a.astype(np.float64),e.astype(np.float64)
    m=5*N-3*p
    ids=np.arange(1,m+1)
    l=70*N-46*p
    digest_all=sha256()
    at_2=[]
    count=0
    for tag,start,width in ((3,49*p+l,p-l-1),(2,50*p,2)):
        co=np.asarray(minors(CELLS[tag],p),dtype=np.int64)
        assert len(co)==36
        yp=np.array([pow(2,i,p) for i in range(36)],dtype=np.float64)
        for j0 in range(0,width,8):
            num=min(8,width-j0)
            vs=np.zeros((num,36,n),dtype=np.float64)
            for off in range(num):
                gamma=np.asarray(coordinates(75*N,m,start+j0+off,p))
                for k in range(-3,36):
                    z=(co[:,k+3,None]*gamma[None,:])%p
                    ctr=5*N+k*p
                    vs[off][:,ctr+ids]=z
                    vs[off][:,ctr-ids]=(-z)%p
            assert np.all(np.any(vs[:,-1,:],axis=1))
            digest_all.update(vs.astype("u1").tobytes(order="C"))
            ca=((vs.reshape(-1,n)@ad)%p).reshape(num,36,n)
            ce=((vs.reshape(-1,n)@ed)%p).reshape(num,36,n)
            assert not np.any(ca[:,0,:]) and not np.any(ce[:,-1,:])
            assert not np.any((ca[:,1:,:]+ce[:,:-1,:])%p)
            at_2.extend((yp@z)%p for z in vs)
            count+=num*37*n
    at_2.append(np.array([pow(2,i,p) for i in range(len(w))],dtype=np.float64)@w%p)
    mat=np.array(at_2,dtype=np.float32)
    rank,_,cols=field.rank_fast(mat.copy(),p)
    assert rank==len(at_2)
    det=determinant_mod(mat[:,cols].astype(int).tolist(),p)
    assert det
    return dict(separated_rows=rank-1,degree=35,checked_coefficient_entries=count,
                separated_ascending_sha256=digest_all.hexdigest(),
                independent_at_2=rank,pivot_columns=cols,minor_in_natural_order=det)


def structure_only(N,p):
    a=field.digit_matrix(N,p,0)
    e=(field.digit_matrix(N,p,1)-a)%p
    vec,info=coupled(N,p)
    w=np.array(vec,dtype=np.float64)
    assert original_test(w,a,e,p)
    info=dict(info,zero_coefficient_entries=(len(w)+1)*len(a),
              original_constant_sha256=digest(a),original_slope_sha256=digest(e))
    rows=sample(N,p,2,[2,3],evaluate(vec,2,p))
    assert rows["independent_row_vectors"]==sum(c["predicted"] for c in rows["cells"])+1
    info["independence_at_2"]=rows
    info["all_separated_original_tests"]=separated_test(N,p,a,e,w)
    return a,e,w,info


def compressed(a,e,w):
    field.p=P
    rank,rr,cc=field.rank_fast(a.copy(),P)
    assert rank==R and len(a)==SIZE==R+Q
    taken=set(cc)
    cols=np.array(cc+[i for i in range(SIZE) if i not in taken])
    ap=a[rr[:,None],cols]
    ep=e[rr[:,None],cols]
    lu=field.factor(ap[:R,:R].astype(np.float64))
    # Independent factorization of the selected minor; indices below specify
    # the minor uniquely in *natural* row and column order.
    pivprod=1
    for pivot in lu.diagonal():
        assert int(pivot)%P
        pivprod=pivprod*int(pivot)%P
    minor=dict(omitted_rows=sorted(map(int,rr[R:])),omitted_columns=cols[R:].tolist(),
               determinant_in_elimination_order=pivprod,
               determinant_in_natural_order=pivprod*parity(np.argsort(rr[:R]))%P,
               elimination_rows_sha256=digest(rr,"<u2"),pivot_columns_sha256=digest(cols[:R],"<u2"))
    assert list(cc)==sorted(cc)
    xt=field.solve(lu,ap[R:,:R].T.astype(np.float64),True)
    assert np.array_equal((ap[:R,:R].T.astype(np.float64)@xt)%P,ap[R:,:R].T)
    et=ep[:R,:R].T.astype(np.float64)
    raw=(ep[R:,:R].T-et@xt)%P
    v=field.solve(lu,raw,True)
    assert np.array_equal((ap[:R,:R].T.astype(np.float64)@v)%P,raw)
    del ap, ep
    # First block equation after transposition and reversal, H=A11^(-t) E11^t.
    # The output constraints can only decrease its filtered kernel dimensions.
    allcols=np.empty((R,(DEG+1)*Q),dtype=np.float32)
    z=v
    for i in range(DEG+1):
        allcols[:,i*Q:(i+1)*Q]=z
        if i!=DEG:
            z=(-field.solve(lu,(et@z)%P,True))%P
    rk,rp,cp=field.rank_fast(allcols.copy(),P)
    incr=[sum(col//Q==i for col in cp) for i in range(DEG+1)]
    assert incr==[33]*35+[1]*35+[0] and rk==1190
    # Recover a second, different, degree-70 row from the last new level-69
    # input. Its short tail is recorded sparsely and checked on the original A,E.
    j=cp[-1]-(DEG-1)*Q
    assert 0<=j<Q
    base=allcols[:,cp].astype(np.float64)
    target=(-allcols[:,DEG*Q+j].astype(np.float64))%P
    rel=field.solve(field.factor(base[rp[:rk]].copy()),target[rp[:rk],None])[:,0]
    assert np.array_equal((base@rel)%P,target)
    tail=np.zeros((DEG+1,Q),dtype=np.int32)
    for col,h in zip(cp,rel):
        tail[col//Q,col%Q]=int(h)
    tail[-1,j]=1
    terms=[(s,int(k),int(tail[s,k])) for s in range(DEG+1) for k in np.flatnonzero(tail[s])]
    u=np.zeros((DEG+1,R),dtype=np.float64)
    for i in range(DEG):
        for s,k,h in terms:
            if s>i:
                u[i]-=allcols[:,(s-i-1)*Q+k].astype(np.float64)*h
        u[i]%=P
    kk=np.empty((DEG+1,SIZE),dtype=np.float64)
    kk[:,rr[:R]]=((u-tail.astype(np.float64)@xt.T)%P)[::-1]
    kk[:,rr[R:]]=tail[::-1]
    assert original_test(kk,a,e,P) and np.any(kk[0]) and np.any(kk[-1])
    centers=np.array([5*N+k*P for k in range(-3,36)])
    y2=np.array([pow(2,i,P) for i in range(DEG+1)],dtype=np.float64)
    selected=centers[0]
    scalar=int((y2@kk[:,selected])%P)*pow(int((y2@w[:,selected])%P),-1,P)%P
    assert scalar and not np.any((kk[:,centers]-scalar*w[:,centers])%P)
    return dict(index=N,prime=P,size=SIZE,rank_at_zero=R,nonzero_minor=minor,
                krylov_increment_by_level=incr,stabilized_krylov_rank=rk,
                krylov_pivot_columns_sha256=digest(np.asarray(cp),"<u2"),
                alternative_tail_terms=[list(t) for t in terms],alternative_coefficients_sha256=digest(kk),
                alternative_zero_entries=SIZE*(DEG+2),
                alternative_center_factor_relative_to_structural=scalar)


def run():
    _,_,_,control=structure_only(101,151)
    print("Checked the coupled row on the original (101,151) pencil.",file=sys.stderr,flush=True)
    a,e,w,main=structure_only(N,P)
    print("Checked the coupled row and 33-vector minor at (109,163).",file=sys.stderr,flush=True)
    ranks=compressed(a,e,w)
    return dict(previous_pair=control,second_pair=main,ranks=ranks)


if __name__=="__main__":
    if not __debug__:
        sys.exit("Certificate checks require Python without -O.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit",action="store_true")
    args=parser.parse_args()
    data=run()
    if args.emit:
        print(json.dumps(data,indent=2))
    else:
        assert data==json.loads((HERE/"pencil.json").read_text(encoding="utf-8"))
        print("Matched both coupled rows, all original coefficient products, the pivot minor and the Krylov certificate.")

"""Reconstruct and multiply the missing degree-70 left kernel direction.

--derive solves a Krylov dependence from scratch. Default verifies its short
tail certificate, all polynomial coefficients and an actual 29-vector minor
at a fixed specialization, without using the Krylov dependence calculation.
"""
import argparse,json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from field import digit_matrix, factor, rank_fast, solve
from lifts import sample

HERE=Path(__file__).resolve().parent
p=151; n=5858; r=5829; q=n-r; k=70


def pencil():
    a=digit_matrix(101,p,0); e=(digit_matrix(101,p,1)-a)%p
    rk,rr,cc=rank_fast(a.copy(),p)
    assert rk==r
    taken=set(cc); cp=np.array(cc+[i for i in range(n) if i not in taken])
    ap=a[rr[:,None],cp]; ep=e[rr[:,None],cp]
    lu=factor(ap[:r,:r].astype(np.float64))
    xt=solve(lu,ap[r:,:r].T.astype(np.float64),True)
    assert np.array_equal((ap[:r,:r].T.astype(np.float64)@xt)%p,ap[r:,:r].T)
    et=ep[:r,:r].T.astype(np.float64)
    raw=(ep[r:,:r].T-et@xt)%p
    v=solve(lu,raw,True)
    return a,e,rr,lu,et,xt,v


def derive(lu,et,v):
    # S_i = (-H)^i V in the transposed, normalized pencil. A level-69
    # pivot supplies an input coordinate not realizable by degree <= 69.
    allcols=np.empty((r,(k+1)*q),dtype=np.float32)
    b=v
    for j in range(k+1):
        allcols[:,j*q:(j+1)*q]=b
        if j!=k: b=(-solve(lu,(et@b)%p,True))%p
    rank,rows,cols=rank_fast(allcols[:,:k*q].copy(),p)
    assert rank==1050 and sum(c>=(k-1)*q for c in cols)==1
    j=cols[-1]-(k-1)*q
    base=allcols[:,cols].astype(np.float64)
    target=(-allcols[:,k*q+j].astype(np.float64))%p
    ker=solve(factor(base[rows[:rank]].copy()),target[rows[:rank],None])
    assert np.array_equal((base@ker)[:,0]%p,target)
    tail=np.zeros((k+1,q),dtype=np.int64)
    for h,w in zip(cols,ker[:,0]): tail[h//q,h%q]=int(w)
    tail[-1,j]=1
    return tail


def verify(tail,a,e,rr,lu,et,xt,v):
    assert tail.shape==(k+1,q) and np.all((0<=tail)&(tail<p))
    # Normalized reversed pencil: (lambda I+H)u + V*t=0.
    t=tail.astype(np.float64)
    u=np.zeros((k+1,r),dtype=np.float64)
    for i in range(k,0,-1):
        u[i-1]=(-solve(lu,((et@u[i])%p)[:,None],True)[:,0]-v@t[i])%p
    assert not np.any((solve(lu,((et@u[0])%p)[:,None],True)[:,0]+v@t[0])%p)
    coeff=np.empty((k+1,n),dtype=np.float64)
    # Undo the column subtraction on the transposed permuted matrix. Reverse
    # coefficients to convert lambda*A+E to the ORIGINAL pencil A+Y*E.
    coeff[:,rr[:r]]= ((u-t@xt.T)%p)[::-1]
    coeff[:,rr[r:]]= t[::-1]
    assert np.any(coeff[0]) and np.any(coeff[-1])
    # Direct check on the original, unpermuted rows, all coefficients 0..71.
    ca=(coeff@a)%p; ce=(coeff@e)%p
    assert not np.any(ca[0]) and not np.any(ce[-1])
    assert not np.any((ca[1:]+ce[:-1])%p)
    y=2
    at=(np.array([pow(y,i,p) for i in range(k+1)],dtype=np.float64)@coeff)%p
    trial=sample(101,p,y,[2,3],list(map(int,at)))
    assert trial['independent_row_vectors']==29
    return dict(degree=k,tail_size=[k+1,q],tail_nonzeros=int(np.count_nonzero(tail)),
                coefficients_sha256=sha256(coeff.astype('u1').tobytes()).hexdigest(),
                checked_zero_column_coefficients=(k+2)*n,rank_witness_at_y2=trial)


if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--derive',action='store_true',help='recreate the 71 x 29 tail')
    arg.add_argument('--emit',action='store_true')
    cmd=arg.parse_args()
    if not __debug__: sys.exit('Use Python without -O: assertions are certificate checks.')
    a,e,rr,lu,et,xt,v=pencil()
    if cmd.derive:
        tail=derive(lu,et,v)
        if cmd.emit:
            print(json.dumps(tail.tolist(),separators=(',',':')),flush=True)
        else:
            assert np.array_equal(tail,np.array(json.loads((HERE/'missing-tail.json').read_text())))
    else:
        tail=np.array(json.loads((HERE/'missing-tail.json').read_text()))
    report=json.dumps(verify(tail,a,e,rr,lu,et,xt,v),indent=2)+'\n'
    if cmd.emit: print(report,end='')
    else:
        assert report==(HERE/'missing.json').read_text()
        print('Matched degree-70 vector, 421776 zero entries and 29-vector test at Y=2.')

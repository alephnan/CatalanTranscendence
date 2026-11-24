"""First Smith layers modulo p^2 for constant, leading and residue-class values."""
from hashlib import sha256
from math import comb
from pathlib import Path
import argparse, json, sys

import numpy as np
from field import WORK, rank_fast
from moments import (constant_matrix, leading_matrix, slope_matrix, compare_digits,
                     reduceQ, smith_first)
from base_matrices import base_matrix, row_form, chebyshev_rows, determinant_mod
sys.path.insert(0, str(WORK/'DET-proposal-alephnan-20261123-conjugate-minors'))
from blocks import top_blocks, row_multiplier, arcsine


def digest(a, dtype):
    return sha256(a.astype(dtype).tobytes(order='C')).hexdigest()


def controls():
    # Compare three generators against exact Fraction formulas at every
    # position at toy N=1. All are reductions mod p^2 (not just mod p).
    p=17; q=p*p
    a=constant_matrix(1,p); slope=slope_matrix(1,p); top=leading_matrix(1,p)
    ar, _, lo=top_blocks()
    direct_top=[[reduceQ(x,q) for x in row] for row in ar]+[
        [reduceQ(q*x,q) for x in row] for row in lo]
    assert top.tolist()==direct_top
    assert a.tolist()==[[reduceQ(q*x,q) for x in row] for row in base_matrix()[:58]]
    tt=chebyshev_rows(52,1)
    aa=[arcsine(k) for k in range(78)]
    for r in range(58):
        pol=row_form(tt[abs(r-5)],74,3)
        raw=[sum(4*c*aa[i-j] for i,c in pol if i>=j) for j in range(9,70)]
        for col in range(58):
            x=sum((-1)**v*comb(3,v)*raw[col+v] for v in range(4))
            assert int(slope[r,col])==reduceQ(x,q)
    # Signed unit-pivot factor and first-layer determinant checked against
    # small integer determinants with row swaps and missing pivot columns.
    # Distinct exact determinant routine in the older base package.
    from base_matrices import rational_determinant
    for mat in ([[0,17,1],[1,0,0],[0,0,1]],[[0,0,17],[0,34,0],[2,0,1]],
                [[3,4,5],[2,1,8],[9,0,2]],[[3,3,3],[3,20,3],[3,3,37]]):
        m=np.array(mat,dtype=np.uint16)
        rr,rp,cp=rank_fast(np.array(m%p,dtype=np.float32),p,2)
        _,rm,unit=smith_first(m,p,rr,rp,cp,block=2)
        val=unit*determinant_mod(rm.tolist(),p)%p
        det=rational_determinant(mat,1)
        assert reduceQ(det/(p**(len(mat)-rr)),p)==val
    return {'N':1,'prime':p,'modulus':q,'entries_per_generator':58**2,
            'literal_generators':['constant','slope','leading'],'scalar_smith_controls':4}


def layer(matrix,p):
    n=len(matrix)
    r,rp,cp=rank_fast(np.array(matrix%p,dtype=np.float32),p)
    s,residual,unit=smith_first(matrix,p,r,rp,cp)
    rd=determinant_mod(residual.tolist(),p)
    assert (s==n-r)==bool(rd)
    return dict(size=n,rank_mod_prime=r,residual_rank=s,
                signed_unit_pivots_mod_prime=unit,residual_det_mod_prime=rd,
                det_over_prime_to_corank_mod_prime=(unit*rd)%p,
                matrix_sha256=digest(matrix,'<u2'),residual_sha256=digest(residual,'<u2')),residual


def local_certificate():
    small=controls()
    N,p=101,151
    C=constant_matrix(N,p)
    cd=compare_digits(C,N,p)
    lc,R0=layer(C,p)
    assert lc['rank_mod_prime']==5829 and lc['residual_rank']==29
    assert np.array_equal(R0,np.loadtxt(Path(__file__).parent/'residual-constant.csv',dtype=int,delimiter=','))
    print('Constant layer confirmed:',lc['residual_det_mod_prime'],file=sys.stderr,flush=True)
    L=slope_matrix(N,p)
    pts={}
    # Test unit residue classes on the Newton edge, not ranks alone.
    for y in (1,2,-1):
        m=((C.astype(np.int32)+y*L.astype(np.int32))%(p*p)).astype(np.uint16)
        cd_y=compare_digits(m,N,p,y)
        ly,_=layer(m,p)
        assert ncorank(ly)>=29
        ly['det_over_p29_mod_p']=ly['det_over_prime_to_corank_mod_prime'] if ncorank(ly)==29 else 0
        ly['digit_sha256']=cd_y
        pts[y]=ly
        print('Unit-residue layer at',y,':',ly['det_over_p29_mod_p'],file=sys.stderr,flush=True)
    del C,L,m
    lt,Rt=layer(leading_matrix(N,p),p)
    assert lt['rank_mod_prime']==5829 and lt['residual_rank']==29
    assert np.array_equal(Rt,np.loadtxt(Path(__file__).parent/'residual-leading.csv',dtype=int,delimiter=','))
    u=row_multiplier((58,9,3,5,3),N)%p
    lt['row_multiplier_mod_prime']=u
    lt['scaled_pencil_top_over_p29_mod_p']=u*lt['det_over_prime_to_corank_mod_prime']%p
    print('Leading layer confirmed:',lt['residual_det_mod_prime'],file=sys.stderr,flush=True)
    return dict(small_control=small,N=N,prime=p,modulus=p*p,constant_digit_sha256=cd,
                constant=lc,tested_residues=pts,leading=lt)


def ncorank(layer_dict):
    return layer_dict['size']-layer_dict['rank_mod_prime']


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit',action='store_true')
    arg=parser.parse_args()
    if not __debug__: sys.exit('Use Python without -O: assertions are certificate checks.')
    result=json.dumps(local_certificate(),indent=2)+'\n'
    if arg.emit: print(result,end='')
    else:
        assert result==(Path(__file__).parent/'local.json').read_text()
        print('Matched all Smith layers, residue-class tests and matrix digests.')

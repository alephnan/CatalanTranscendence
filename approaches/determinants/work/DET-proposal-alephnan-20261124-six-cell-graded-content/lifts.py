"""Specialize each of the six kernel constructions; multiply by all original columns."""
import argparse, json, sys
from functools import lru_cache
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path

from geometry import CELLS, geometry
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'DET-proposal-alephnan-20261124-off-index-content'))
from digits import packed_rows, residue
from importlib.util import spec_from_file_location, module_from_spec
spec=spec_from_file_location('off_index_replay',HERE.parent/'DET-proposal-alephnan-20261124-off-index-content'/'replay.py')
upstream=module_from_spec(spec); spec.loader.exec_module(upstream)
kernel,packed_lincomb=upstream.kernel,upstream.packed_lincomb
from base_matrices import rational_moments, chebyshev_rows


@lru_cache(None)
def small_table():
    m,z=rational_moments(56)
    return m,z,chebyshev_rows(36,1),chebyshev_rows(35,2)


def coarse(cell,p,y):
    K,c,s=cell
    m,z,tt,uu=small_table()
    arc=lambda i: comb(i,i//2)*pow(2,-i,p)%p if i>=0 and not i%2 else 0
    w=(1,-2,1)
    rows=[[] for _ in range(K-1)]
    for k in range(-3,K-3):
        aa,bb={},{}
        for j,v in enumerate(w):
            for a,u in enumerate(tt[abs(k)]):
                i=c+j-a
                bb[i]=bb.get(i,0)+v*u
            if k:
                sg=1 if k>0 else -1
                for a,u in enumerate(uu[abs(k)-1]):
                    for sh,vs in ((-1,1),(1,-1)):
                        i=c+j-a+sh
                        aa[i]=aa.get(i,0)+v*sg*u*vs
        # Row-side filter is in aa,bb; take the column-side second difference.
        for j,J in enumerate(range(s,s+K-1)):
            value=0
            for v,t in enumerate(w):
                col=J+v
                value+=t*(sum(a*(residue(m[i-1][col],p)+4*y*(-1)**((p-1)//2)*arc(i-col-1))
                                for i,a in aa.items())-
                          residue(F(3,2),p)*sum(b*residue(z[i][col],p) for i,b in bb.items()))
            rows[j].append(value%p)
    return rows


def coefficients(N,p,c,M,l,a,i):
    target=[0]*M
    for j in range(a+1):
        pos=75*N-1-(c*p+l+i+j)
        assert 0<=pos<M
        target[pos]=(-1)**j*comb(a,j)%p
    u=chebyshev_rows(max(1,M-1),2)
    gamma=[0]*M
    for t in range(M-1,-1,-1):
        m=target[t]*pow(2*u[t][-1],-1,p)%p
        gamma[t]=m
        for j,x in enumerate(u[t]): target[j]=(target[j]-2*m*x)%p
    assert not any(target)
    return gamma


def sample(N,p,y,cells,extra=None):
    n=58*N
    rows,lanes=packed_rows(N,p,y)
    kernel_vectors=[]
    data=[]
    for pos in cells:
        K,c,s=cell=CELLS[pos]
        M,l,u,r,g=geometry(N,p,cell)
        assert g>0
        a=max(0,-r); W=u-l-max(r,0)
        co=coarse(cell,p,y)
        profiles=kernel(co,p)
        w=profiles[0]
        assert any(w) and all(sum(v*z for v,z in zip(w,row))%p==0 for row in co)
        templates=[]; images=[]
        for i in range(W):
            gamma=coefficients(N,p,c,M,l,a,i)
            vec={}
            for k,hk in enumerate(w,-3):
                for t,z in enumerate(gamma,1):
                    v=hk*z%p
                    if not v: continue
                    upper,lower=5*N+k*p+t,5*N+k*p-t
                    assert 0<=lower<upper<n and lower not in vec and upper not in vec
                    vec[upper]=v; vec[lower]=(-v)%p
            templates.append(vec)
            images.append(packed_lincomb(rows,vec.items(),lanes))
        first=[[(row>>(lanes.width*j)) & lanes.digit for row in images] for j in range(a)]
        lift=kernel(first,p,W)
        assert len(lift)>=g
        for rel in lift:
            # Check the actual row vectors, not just their predicted raw support.
            true=[0]*n
            for h,vec in zip(rel,templates):
                if not h: continue
                for t,z in vec.items(): true[t]=(true[t]+h*z)%p
            assert any(true)
            assert packed_lincomb(rows,enumerate(true),lanes)==0
            kernel_vectors.append(true)
        data.append(dict(cell=[K,c,s],predicted=g,checked=len(lift),templates=W,
                         initial_conditions=a,coarse_nullity=len(profiles)))
    # A second row-space elimination certifies independence across overlapping cells.
    if extra is not None:
        assert len(extra)==n and any(extra)
        assert packed_lincomb(rows,enumerate(extra),lanes)==0
        kernel_vectors.append(extra)
    pivots={}
    digest=sha256()
    for row in kernel_vectors:
        digest.update(bytes(row))
        v=row.copy()
        for i in sorted(pivots):
            if v[i]:
                f=v[i]; v=[(a-f*b)%p for a,b in zip(v,pivots[i])]
        i=next((j for j,vv in enumerate(v) if vv),None)
        assert i is not None
        f=pow(v[i],-1,p)
        pivots[i]=[z*f%p for z in v]
    return dict(N=N,prime=p,y=y,full_columns=n,cells=data,
                independent_row_vectors=len(pivots),vectors_sha256=digest.hexdigest())


def calc():
    return [sample(*z) for z in ((87,127,2,[0]),(123,181,2,[1]),
                                  (101,151,2,[2,3]),(82,127,2,[4]),(81,127,2,[5]))]


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit',action='store_true'); arg=parser.parse_args()
    if not __debug__: sys.exit('Use Python without -O: assertions are certificate checks.')
    text=json.dumps(calc(),indent=2)+'\n'
    if arg.emit: print(text,end='')
    else:
        assert text==(HERE/'lifts.json').read_text()
        print('Matched full-column, independent-vector checks for all six cells.')

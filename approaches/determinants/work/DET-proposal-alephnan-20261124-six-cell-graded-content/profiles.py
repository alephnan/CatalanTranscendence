"""Give explicit low-degree coarse polynomials for all 28 template directions.

Interpolate the signed maximal minors; then test the kernel identity coefficient
by coefficient in F_151[Y] and the held-out specialization at 2 directly.
"""
import argparse,json,sys
from hashlib import sha256
from pathlib import Path
from lifts import coarse,upstream
from geometry import CELLS

p=151


def profile(cell):
    k=cell[0]; m=k-1
    a=coarse(cell,p,0); one=coarse(cell,p,1)
    b=[[(x-y)%p for x,y in zip(ro,ra)] for ro,ra in zip(one,a)]
    def matrix(y):
        return [[(x+y*z)%p for x,z in zip(ra,rb)] for ra,rb in zip(a,b)]
    # Degree <= m for every maximal minor of an affine pencil. The m+1
    # symmetric interpolation points omit 2, used below as a held-out value.
    points=[(3+i)%p for i in range(m+1)]
    vals=[upstream.cofactors(matrix(i),p) for i in points]
    coef=[[0]*k for _ in range(m+1)]; basis=[1]
    for j in range(m+1):
        for i,bi in enumerate(basis):
            coef[i]=[(u+bi*v)%p for u,v in zip(coef[i],vals[0])]
        vals=[[(b-a)%p for a,b in zip(x,y)] for x,y in zip(vals,vals[1:])]
        if j<m:
            shift=points[j]
            basis=[(u-shift*v)*pow(j+1,-1,p)%p
                   for u,v in zip([0]+basis,basis+[0])]
    zero=[0]*k
    for i in range(m+2):
        c=coef[i] if i<=m else zero
        prev=coef[i-1] if i else zero
        for ar,br in zip(a,b):
            assert (sum(x*y for x,y in zip(ar,c))+sum(x*y for x,y in zip(br,prev)))%p==0
    while not any(coef[-1]): coef.pop()
    def value(y):
        return [sum(c[j]*pow(y,i,p) for i,c in enumerate(coef))%p for j in range(k)]
    assert value(2)==upstream.cofactors(matrix(2),p) and any(value(2))
    assert len(coef)-1==35
    return dict(cell=list(cell),degree=len(coef)-1,centers=list(range(-3,k-3)),
                maximal_minor_checks=(m+2)*m,nonzero_at_2=True,
                ascending_coefficients_sha256=sha256(bytes(x for c in coef for x in c)).hexdigest(),
                ascending_coefficients=coef)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit',action='store_true'); cmd=parser.parse_args()
    if not __debug__: sys.exit('Use Python without -O: assertions are certificate checks.')
    result=json.dumps([profile(CELLS[i]) for i in (2,3)],separators=(',',':'))+'\n'
    if cmd.emit: print(result,end='')
    else:
        assert result==(Path(__file__).parent/'profiles.json').read_text()
        print('Matched both degree-35 polynomial profiles and all coefficient identities.')

"""Exact six-cell lower envelope, area, rounding and replayable finite controls."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from pathlib import Path
import argparse, json, sys

CELLS=((40,51,7),(40,50,6),(39,50,7),(39,49,6),(38,48,6),(37,47,6))
EXPECTED=(F(152,131835),F(1,64872),F(1,4042),F(11,1911),F(53,11780),F(1,22792))
TOTAL=F(293172431280257,25025499251142390)


def geometry(N,p,cell):
    K,c,s=cell
    r=3*N-2*p
    M=min((p-1)//2,5*N-3*p,53*N-1-(K-4)*p)
    lo=max(0,70*N-(s+K+1)*p,75*N-c*p-M)
    hi=min(p,9*N-(s-1)*p,75*N-c*p+r)
    return M,lo,hi,r,max(0,hi-lo-abs(r))


def lines(cell):
    """Return all affine forms a+b*t in the min defining limiting gain."""
    K,c,s=cell
    m=[(0,F(1,2)),(5,-3),(53,4-K)]
    u=[(0,1),(9,1-s),(78,-c-2)]
    l=[(0,0),(70,-s-K-1)]+[(75-a,-c-b) for a,b in m]
    return {(v-x+3*sgn,w-y-2*sgn) for v,w in u for x,y in l for sgn in (-1,1)}


def polygon(cell):
    # A minimum of affine functions is affine between successive pairwise
    # intersections; include the zero line for the final positive part.
    forms=lines(cell)
    xs={F(1),F(2)}
    for (a,b),(c,d) in combinations(forms|{(0,0)},2):
        if b!=d:
            x=F(c-a,b-d)
            if 1<x<2: xs.add(x)
    vertices=[]
    for x in sorted(xs):
        y=max(F(0),min(a+b*x for a,b in forms))
        while len(vertices)>=2:
            v,w=vertices[-2]; z,t=vertices[-1]
            if (y-t)*(z-v)!=(t-w)*(x-z): break
            vertices.pop()
        vertices.append((x,y))
    while len(vertices)>1 and vertices[1][1]==0: vertices.pop(0)
    while len(vertices)>1 and vertices[-2][1]==0: vertices.pop()
    return vertices


def area(v):
    return sum((x2-x1)*(y1+y2)/2 for (x1,y1),(x2,y2) in zip(v,v[1:]))


def calc():
    doc=[]; polys=[polygon(cell) for cell in CELLS]
    for cell,v,expected in zip(CELLS,polys,EXPECTED):
        assert area(v)==expected
        for k,c,s in [cell]:
            doc.append(dict(K=k,cell=c,s=s,vertices=[[str(x),str(y)] for x,y in v],area=str(area(v))))
    assert sum(map(area,polys))==TOTAL
    # Repeated fine cell c=50 is active in disjoint ranges; the only overlap
    # of any two positive tents is c=49 and 50 at K=39 on the r>0 side.
    for i,j in combinations(range(6),2):
        if max(polys[i][0][0],polys[j][0][0])<min(polys[i][-1][0],polys[j][-1][0]):
            assert (i,j)==(2,3) and min(polys[i][-1][0],polys[j][-1][0])<=F(3,2)

    checked=positive=0
    first=[None]*6
    for N in range(79,301):
        for p in range(N+1,2*N+1):  # primes AND composites; no rank claims here
            for i,cell in enumerate(CELLS):
                k,c,s=cell; M,l,u,r,g=geometry(N,p,cell)
                # Independent fractional interpolation of the certified hull.
                # Integer arithmetic, including at every finite endpoint.
                v=polys[i]
                def compare(x): return p*x.denominator-N*x.numerator
                if compare(v[0][0])<0 or compare(v[-1][0])>0:
                    assert g==0
                else:
                    t=F(p,N)
                    ends=next(((a,b) for a,b in zip(v,v[1:]) if a[0]<=t<=b[0]),None)
                    if ends is None: raise ArithmeticError((N,p,cell,'endpoint'))
                    (x,y),(z,w)=ends
                    ideal=N*(y+(t-x)*(w-y)/(z-x))
                    assert 0<=ideal-g<=1
                if i==3 and 73*N<49*p and 39*p<59*N and 2*p!=3*N:
                    assert g==(49*p-73*N if 2*p<=3*N else max(0,59*N-39*p-1))
                if i==1 and 25*N<17*p and 36*p<53*N:
                    assert g==max(0,min(17*p-25*N,53*N-36*p)-1)
                checked+=1
                if not g: continue
                positive+=1
                assert M>0 and 2*M<p and 0<=l<u<=p
                assert 5*N-3*p-M>=0 and 5*N+(k-4)*p+M<58*N
                assert c*p+l>=75*N-M and c*p+u-r<=75*N
                assert (s-1)*p+u<=9*N and (s+k-1)*p+l>=70*N-2*p
                if first[i] is None and all(p%q for q in range(2,isqrt(p)+1)):
                    first[i]=[N,p,g]
    for row,z in zip(doc,first): row['first_positive_prime_pair_N_79_to_300']=z
    assert all(first)
    return dict(profiles=doc,area_sum=str(TOTAL),finite_geometry_pairs_times_profiles=checked,
                positive_integer_geometries=positive,
                N101_p151_gains=[geometry(101,151,x)[-1] for x in CELLS])


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit',action='store_true'); arg=parser.parse_args()
    if not __debug__: sys.exit('Use Python without -O: assertions are certificate checks.')
    data=json.dumps(calc(),indent=2)+'\n'
    if arg.emit: print(data,end='')
    else:
        assert data==(Path(__file__).parent/'geometry.json').read_text()
        print('Matched the six exact polylines, integral and integer endpoint checks.')

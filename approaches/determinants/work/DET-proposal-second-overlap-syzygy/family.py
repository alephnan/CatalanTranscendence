"""Endpoint, area and independent exact higher-r row tests."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import accumulate
import json
from pathlib import Path
import sys

from coupled import HERE, coordinates
from geometry import CELLS, geometry
from lifts import coarse, kernel, packed_rows, packed_lincomb


def gain(N,p):
    return max(0,min(47*p-70*N,3*N-2*p))


def endpoints():
    count=inside=0
    for N in range(79,1001):
        for p in range(N+1,2*N+1):  # geometry only; include composite integers too
            count+=1
            extra=gain(N,p)
            if not (70*N<47*p and 2*p<3*N):
                assert extra==0
                continue
            inside+=1
            old=[geometry(N,p,x)[-1] for x in CELLS]
            assert old[0:2]+old[4:]==[0]*4
            r=3*N-2*p
            M=8*N-5*p
            l=70*N-46*p
            assert 2*r<p and 2*M<p and 0<3*r<l<p
            assert -3*p-M == -5*N-r and 53*N-1+r-35*p-M==16*r-1
            assert 49*p+l==75*N+r-M and 50*p+3*r<=75*N+r
            assert old[2:4]==[2*r,max(0,47*p-70*N-r)]
            assert sum(old)+extra==43*p-64*N
    left,mid,right=F(70,47),F(73,49),F(3,2)
    h=47*mid-70
    assert h==3-2*mid==F(1,49)
    area=(right-left)*h/2
    six=F(293172431280257,25025499251142390)
    assert area==F(1,9212) and (right-mid)*h/2==F(1,9604)
    return dict(integer_geometry_pairs=count,positive=inside,
                vertices=[[str(left),"0"],[str(mid),str(h)],[str(right),"0"]],
                new_tent_area=str(area),combined_rate=str(six+area))


def trials(N,p,y):
    n,g,C=58*N,5*N,75*N
    r=3*N-2*p
    M=8*N-5*p
    l=70*N-46*p
    dims=[p-l,3*r]
    shapes=[]
    # Each column in shapes is a different extended paired row u.
    for cell,exponents in ((CELLS[3],range(49*p+l,50*p)),(CELLS[2],range(50*p,50*p+3*r))):
        co=coarse(cell,p,y)
        null=kernel(co,p)
        assert len(null)==1
        w=null[0]
        for e in exponents:
            gam=coordinates(C+r,M,e,p)
            row=[0]*(n+2*r)
            for k,h in enumerate(w,-3):
                ctr=g+r+k*p
                for t,b in enumerate(gam,1):
                    row[ctr+t]=h*b%p
                    row[ctr-t]=-h*b%p
            shapes.append(row)
    moments=[]
    for j in range(2*r):
        m=[pow(i-g-r,j,p) for i in range(n+2*r)]
        z=[sum(a*b for a,b in zip(m,row))%p for row in shapes]
        if j%2:
            moments.append(z)
        else:
            assert not any(z)
    basis=kernel(moments,p)
    assert len(basis)>=43*p-64*N
    rows,lanes=packed_rows(N,p,y)
    pivots={}
    digest=sha256()
    for combination in basis:
        u=[sum(h*b for h,b in zip(combination,column))%p for column in zip(*shapes)]
        v=u
        for _ in range(2*r):
            v=[x%p for x in accumulate(v)]
        v=[x*pow(2,r,p)%p for x in v]
        assert not any(v[n:])
        v=v[:n]
        assert not packed_lincomb(rows,enumerate(v),lanes)
        digest.update(b''.join(int(z).to_bytes(2,"little") for z in v))
        a=v.copy()
        for i in sorted(pivots):
            if a[i]:
                h=a[i]
                a=[(x-h*z)%p for x,z in zip(a,pivots[i])]
        i=next((j for j,x in enumerate(a) if x),None)
        assert i is not None
        h=pow(a[i],-1,p)
        pivots[i]=[h*x%p for x in a]
    return dict(index=N,prime=p,y=y,r=r,old_gains=[geometry(N,p,CELLS[j])[-1] for j in (3,2)],
                unfiltered_widths=dims,odd_moment_rank=sum(dims)-len(basis),
                independent_rows_checked=len(basis),original_columns=n,
                rows_le_u16_sha256=digest.hexdigest())


if __name__=="__main__":
    if not __debug__:
        sys.exit("Certificate checks require Python without -O.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit",action="store_true")
    parser.add_argument("--full",action="store_true",help="multiply all integrated rows at r=2 and 4")
    args=parser.parse_args()
    name="trials.json" if args.full else "geometry.json"
    data=[trials(N,p,2) for N,p in ((100,149),(190,283))] if args.full else endpoints()
    if args.emit:
        print(json.dumps(data,indent=2))
    else:
        assert data==json.loads((HERE/name).read_text(encoding="utf-8"))
        print("Matched "+name+".")

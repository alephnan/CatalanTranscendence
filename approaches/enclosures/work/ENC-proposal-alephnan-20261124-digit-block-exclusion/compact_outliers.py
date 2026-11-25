"""Recover and verify a small collection of rank-one exclusion tests.

The shifted A/31 certificate disposes of the homogeneous polynomial, and of
single high exponents on which the ordinary modular filters do not decide.
"""
import argparse
import itertools
import json
from pathlib import Path
import tempfile

import numpy as np

from codec import basis_rows, centered_w
from multi_outlier import (MASK, SCALE, certified_caps, make_signatures,
                           signed_low_digits, surviving_patterns, wide_patterns)
from outlier import GUARD, HERE, catalan_interval, center, exact_power, low_digits


def build_filters(basis, ambient, d, b, m, scale, number, output):
    if d not in (ambient,ambient+1):
        raise ValueError("filter discovery supports at most one new coordinate")
    q=1<<b
    data=[]
    for row in basis_rows(basis,ambient+m):
        assert all(x%scale==0 for x in row[ambient:])
        v=[x//scale for x in row[ambient:]]
        data.append((row[:ambient],v))
    if d==ambient:
        candidates=data
    else:
        lo,hi=catalan_interval(b*m+GUARD,True)
        extra=signed_low_digits(d,lo,hi,b,m)
        residuals=[center(-sum(a*x for a,x in zip(v,extra)),q) for w,v in data]
        pairs=sorted(((residuals[i]+residuals[j])%q,i,j)
                     for i,j in itertools.combinations(range(len(data)),2))
        best=[]
        for p,u in zip(pairs,pairs[1:]):
            if len(set(p[1:]+u[1:]))==4:
                best.append((u[0]-p[0],*u[1:],*p[1:]))
        best.sort()
        candidates=[]
        for delta,a,c,e,f in best[:400]:
            vs=[data[k][1] for k in (a,c,e,f)]
            ws=[data[k][0] for k in (a,c,e,f)]
            v=[a+c-e-f for a,c,e,f in zip(*vs)]
            w=[center(a+c-e-f,q) for a,c,e,f in zip(*ws)]+[center(delta,q)]
            candidates.append((w,v))
    candidates.sort(key=lambda p: 13*max(map(abs,p[0]))+7*sum(map(abs,p[1])))
    vectors=[]
    for w,v in candidates:
        if v not in vectors and [-x for x in v] not in vectors:
            vectors.append(v)
            if len(vectors)==number:
                break
    assert len(vectors)==number
    record={'degree':d,'block_bits':b,'blocks':m,'length':15,'multipliers':vectors}
    output.write_text(json.dumps(record,separators=(',',':'))+'\n')
    print("certified input filters generated",len(vectors),"for degree",d)


def load_shifted_numerator(path):
    s=path.read_text().strip()
    # The reference scalar verifier stores its signed numerator in JSON.
    if s.startswith("{"):
        record=json.loads(s)
        assert record["denominator"]==31
        s=record["numerator_hex"]
    return int(s,16)


def shifted_certificate(A,den,d,b,m,lo,hi):
    bits=b*m+GUARD
    one=1<<bits
    if A%den != 1 or den<=15:
        raise ValueError("shift must be 1/den modulo one, with den>15")
    step=den*one
    low=high=one
    err=0
    for e in range(1,d+1):
        low=(low*lo)>>bits
        high=-((-high*hi)>>bits)
        a,c=sorted((A*low,A*high))
        k=(a+step//2)//step
        err=max(err,abs(a-k*step),abs(c-k*step))
    # In units of den*2^bits this checks 14 epsilon+|t|q^-m < 1/den.
    residual=abs(A)<<GUARD
    assert 14*err+residual<one,"shift fails for the homogeneous family"
    return err,residual


def distance_from_integer(a,c,step):
    """Lower bound times step for the distance of [a,c]/step to Z."""
    ka,ra=divmod(a,step)
    kc,rc=divmod(c,step)
    return min(ra,step-rc) if ka==kc else 0


def verify(opts):
    record=json.loads(opts.filters.read_text())
    d,b,m=record['degree'],record['block_bits'],record['blocks']
    K=record['length']
    assert K==15 and b>=56 and m>0
    q=1<<b
    bits=b*m+GUARD
    lo,hi=catalan_interval(bits,True)
    columns=low_digits(lo,hi,d,b,m)
    vectors=record['multipliers']
    assert len(vectors)>=2 and all(len(v)==m for v in vectors)
    rows=[]
    W=[];V=[]
    for v in vectors:
        w=centered_w(columns,v,q)
        W.append(max(map(abs,w))); V.append(sum(map(abs,v)))
        rows.append((w+v,0,0,0))
    A=load_shifted_numerator(opts.shift)
    den=opts.denominator
    err,residual=shifted_certificate(A,den,d,b,m,lo,hi)
    caps=certified_caps(K,b*m,opts.minima)
    if opts.at_most:
        caps[opts.at_most+1]=min(d,caps.get(opts.at_most+1,d))
    count=1
    while caps.get(count+1,d+1)>d:
        count+=1
        if count>6:
            raise ValueError("outside the supported join order")
    def tolerances(r):
        costs=[(K-1-r)*w+7*v for w,v in zip(W,V)]
        bounds=[(x*SCALE+q-1)//q+r for x in costs]
        assert all(0<=t<SCALE//2 for t in bounds)
        return bounds
    print("shift certified; denominator",den,"degree",d,"ordinary rows",len(rows),flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        sig,tail=make_signatures(rows,d,b,m,lo,hi,0,opts.scanner,Path(tmp))
    assert tail and caps[2]<tail
    # The sentinel has G^D<q^-m/2. This stronger check handles every such D.
    assert 2*(13*err+residual)+residual<2*(1<<bits),"shift fails at infinite tail"
    bounds=tolerances(1)
    selected=np.ones(len(sig)-1,dtype=bool)
    for k,tol in enumerate(bounds):
        residue=((sig[:-1,k]+SCALE//2)&MASK)-SCALE//2
        selected &= np.abs(residue)<=tol
    single=np.flatnonzero(selected)+d+1
    unresolved=[]
    for degree in single:
        degree=int(degree)
        low,high=exact_power(degree,lo,hi,bits)
        target=13*err+residual
        allowed=False
        for a0 in range(-14,15):
            if not a0:continue
            scale=a0*A*(1<<bits)
            a,c=sorted((A*low+scale,A*high+scale))
            if distance_from_integer(a,c,den<<bits)<=target:
                allowed=True
                break
        if allowed:
            # A compressed match can still be eliminated by the exact rows.
            digits=signed_low_digits(degree,lo,hi,b,m)
            if all(abs(center(sum(a*x for a,x in zip(v,digits)),q))<=13*w+7*n
                   for v,w,n in zip(vectors,W,V)):
                unresolved.append((degree,))
    print("single compressed matches",len(single),"unresolved",len(unresolved),flush=True)
    for r in range(2,count+1):
        bounds=tolerances(r)
        if r<=3:
            matches=surviving_patterns(sig,d,caps,r,bounds,len(sig))
        else:
            matches=wide_patterns(sig,d,caps,r,bounds,opts.wide_program)
        nmatch=0
        for terms in matches:
            nmatch+=1
            # Fail closed whenever a compressed multiple-unit survivor remains.
            unresolved.append(terms)
        print("high units",r,"compressed matches",nmatch,flush=True)
    if unresolved:
        print("unresolved examples",unresolved[:10],flush=True)
        return False
    print("All stated normalized length-15 cases have |P(G)| >= 2^(-%d)."%(b*m),flush=True)
    return True


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    actions=p.add_subparsers(dest="action",required=True)
    build=actions.add_parser("build")
    build.add_argument("basis",type=Path);build.add_argument("output",type=Path)
    for key in ("ambient","degree","block_bits","blocks"):build.add_argument(key,type=int)
    build.add_argument("--scale",type=int,default=32);build.add_argument("--number",type=int,default=6)
    test=actions.add_parser("verify")
    test.add_argument("filters",type=Path);test.add_argument("shift",type=Path);test.add_argument("minima",type=Path)
    test.add_argument("--denominator",type=int,default=31)
    test.add_argument("--at-most",type=int,choices=range(1,7))
    test.add_argument("--scanner",type=Path,default=HERE/"outlier_scan")
    test.add_argument("--wide-program",type=Path,default=HERE/"wide_join")
    o=p.parse_args()
    if o.action=="build":
        build_filters(o.basis,o.ambient,o.degree,o.block_bits,o.blocks,o.scale,o.number,o.output)
    elif not verify(o): raise SystemExit(1)

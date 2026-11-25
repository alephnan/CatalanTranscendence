"""Degree-615 modular component for the all-degree coefficient-length-17 bound."""
import argparse
import hashlib
import re
import subprocess
import json
from pathlib import Path
import tempfile

import numpy as np

from codec import centered_w
from compact_outliers import distance_from_integer,load_shifted_numerator,shifted_certificate
from compact_sixteen import mixed_matches
from multi_outlier import SCALE,MASK,make_signatures
from outlier import GUARD,HERE,catalan_interval,exact_power,low_digits


def exponent_cap(r,previous_bits,threshold,lo,hi,bits):
    previous=1<<(bits-previous_bits)
    def excludes(e):
        return r*exact_power(e,lo,hi,bits)[1]+threshold<previous
    first,after=0,500000
    assert excludes(after)
    while after-first>1:
        mid=(after+first)//2
        if excludes(mid):after=mid
        else:first=mid
    return first


def signed_pair_count(first,last,third,d):
    # For E2=q with E3<=q, the 4*min(...) candidates lose two at a tied q.
    return sum(4*(min(q,third)-d)-2*(q<=third) for q in range(first,last+1))


def run_slices(path,d,rows,n,cap2,cap3,tolerances,args,working):
    file=Path(path)
    commitment=hashlib.sha256()
    with file.open('rb') as inp:
        while chunk:=inp.read(1024*1024):commitment.update(chunk)
    commitment.update(args.inverted.read_bytes())
    commitment.update(str((d,rows,n,cap2,cap3,tolerances)).encode())
    digest=commitment.hexdigest()
    folder=args.journal or working/"slices"
    folder.mkdir(parents=True,exist_ok=True)
    totals=[0,0,0,0]
    for first in range(d+1,cap2+1,args.chunk):
        last=min(first+args.chunk-1,cap2)
        store=folder/f"{first}-{last}.json"
        if store.exists():
            record=json.loads(store.read_text())
            assert record['commitment']==digest and record['interval']==[first,last]
            data=record['counts']
        else:
            command=[args.inverted,path,d,rows,n,first,last,cap3,*tolerances]
            result=subprocess.run(list(map(str,command)),capture_output=True,text=True,check=True)
            match=re.search(r'signed pairs (\d+), positive bins (\d+), legal visits (\d+), survivors (\d+)',result.stderr)
            assert match
            data=list(map(int,match.groups()))
            if result.stdout or data[-1]:
                print("unresolved candidates",result.stdout[:1000],flush=True)
                return False
            record={'commitment':digest,'interval':[first,last],'counts':data}
            temp=store.with_suffix('.tmp')
            temp.write_text(json.dumps(record,separators=(',',':'))+'\n')
            temp.replace(store)
        assert data[0]==signed_pair_count(first,last,cap3,d) and data[-1]==0
        totals=[a+b for a,b in zip(totals,data)]
        print("through second exponent",last,"aggregate signed pairs",totals[0],flush=True)
    print("complete triple counts",totals,flush=True)
    return True


def run(args):
    record=json.loads(args.filters.read_text());d,b,m=record['degree'],record['block_bits'],record['blocks']
    assert (d,b,m)==(615,512,64)
    bits=b*m+GUARD;level=1<<bits;q=1<<b;threshold=1<<(bits-32768)
    lo,hi=catalan_interval(bits,True)
    cols=low_digits(lo,hi,d,b,m)
    rows=[];cost=[]
    for v in record['multipliers']:
        assert len(v)==m
        w=centered_w(cols,v,q)
        rows.append((w+v,0,0,0));cost.append((max(map(abs,w)),sum(map(abs,v))))
    def limits(r):
        t=[(((16-r)*w+8*u)*SCALE+q-1)//q+r for w,u in cost]
        assert len(t)>=3 and max(t)<SCALE//2
        return t
    A=load_shifted_numerator(args.shift)
    eta,_=shifted_certificate(A,31,d,b,m,lo,hi)
    residual=abs(A)*threshold
    assert 16*eta+residual<level
    caps={r:exponent_cap(r,k,threshold,lo,hi,bits) for r,k in [(2,12288),(3,12288)]}
    # At four high units the length-14 remainder contains E4>=616,
    # so the degree-616 predecessor gives the absolute lower bound 2e-30.
    cap3four=next(e-1 for e in range(616,1200) if (3*exact_power(e,lo,hi,bits)[1]+threshold)*10**30<2*level)
    cap4=631
    print('second cap, third cap, four-high third cap, residual fourth cap',caps[2],caps[3],cap3four,cap4,flush=True)
    with tempfile.TemporaryDirectory() as td:
        work=Path(td)
        sig,tail=make_signatures(rows,d,b,m,lo,hi,0,args.scanner,work)
        assert tail is not None and tail>caps[2] and d+len(sig)==tail
        mask=np.ones(len(sig),dtype=bool)
        for j,t in enumerate(limits(1)):
            val=((sig[:,j]+SCALE//2)&MASK)-SCALE//2
            mask &= np.abs(val)<=t
        singles=(np.flatnonzero(mask[:-1])+d+1).tolist()
        assert 15*eta+residual+abs(A)*exact_power(tail,lo,hi,bits)[1]<level
        if args.singles:args.singles.write_text('\n'.join(map(str,singles))+'\n')
        missed=[]
        for e in singles:
            a,c=exact_power(e,lo,hi,bits);a,c=sorted((A*a,A*c))
            for a0 in range(-16,17):
                if a0 and distance_from_integer(a+(a0<<bits),c+(a0<<bits),31*level)<=15*eta+residual:
                    missed.append((e,a0))
        print('singles, unresolved',len(singles),len(missed),missed[:3],flush=True)
        if missed:raise ArithmeticError('unresolved single exponent')
        # The mixed executable checks cap3<=cap2 even in unused positions.
        for r,cs in [(2,{2:caps[2],3:caps[2],4:caps[2]}),(4,{2:caps[2],3:cap3four,4:cap4})]:
            hits=list(mixed_matches(sig,d,cs,r,limits(r),args.mixed))
            print('high units',r,'remaining',len(hits),hits[:3],flush=True)
            if hits:raise ArithmeticError('unresolved tuple')
        path=work/'three.bin';np.asarray(sig,dtype='<u8').tofile(path)
        success=run_slices(path,d,len(rows),len(sig),caps[2],min(caps[2],caps[3]),limits(3),args,work)
        if not success:raise ArithmeticError('unresolved triple')
        print('All modular cases passed at 2^-32768.',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('filters',type=Path);p.add_argument('shift',type=Path)
    p.add_argument('--scanner',type=Path,default=HERE/'outlier_scan');p.add_argument('--mixed',type=Path,default=HERE/'mixed_box')
    p.add_argument('--inverted',type=Path,default=HERE/'inverted_box');p.add_argument('--chunk',type=int,default=4096)
    p.add_argument('--journal',type=Path);p.add_argument('--singles',type=Path)
    a=p.parse_args();assert a.chunk>0;run(a)

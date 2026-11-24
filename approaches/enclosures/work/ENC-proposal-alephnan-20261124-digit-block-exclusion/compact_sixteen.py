"""Length-16 verification for at most four high units at the compact cutoff."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

import numpy as np

from codec import centered_w
from compact_outliers import distance_from_integer,load_shifted_numerator,shifted_certificate
from multi_outlier import SCALE,MASK,certified_caps,make_signatures
from outlier import GUARD,HERE,catalan_interval,exact_power,low_digits


def mixed_matches(signatures,d,caps,r,tolerances,program,quiet=False):
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/"signatures.bin"
        np.asarray(signatures,dtype="<u8").tofile(path)
        args=[program,path,d,len(signatures),len(tolerances),r,
              caps[2],caps[3],caps[4],*tolerances]
        with subprocess.Popen(list(map(str,args)),stdout=subprocess.PIPE,text=True,
                              stderr=subprocess.DEVNULL if quiet else None) as process:
            for line in process.stdout:
                fields=line.split()
                assert fields[0]=="HIT" and len(fields)==1+2*r
                yield [(int(e),int(sign)) for e,sign in zip(fields[1::2],fields[2::2])]
            if process.wait()!=0:
                raise RuntimeError("noncontiguous circular join failed")


def check(args):
    record=json.loads(args.filters.read_text())
    d,b,m=record['degree'],record['block_bits'],record['blocks']
    assert (d,b,m)==(461,512,64)
    q=1<<b
    bits=b*m+GUARD
    lo,hi=catalan_interval(bits,True)
    cols=low_digits(lo,hi,d,b,m)
    rows=[]
    costs=[]
    for v in record['multipliers']:
        assert len(v)==m
        w=centered_w(cols,v,q)
        rows.append((w+v,0,0,0))
        costs.append((max(map(abs,w)),sum(map(abs,v))))
    A=load_shifted_numerator(args.shift)
    den=31
    err,residual=shifted_certificate(A,den,d,b,m,lo,hi)
    # Threshold E=2^-32768; nonconstant length <=15 gives integral carries <=8.
    assert 15*err+residual<1<<bits
    assert 2*(14*err+residual)+residual<2*(1<<bits)
    caps=certified_caps(16,b*m,args.minima)
    # The preceding degree-256 length-14 certificate supplies m_14 >= 2^-12288.
    cap2=97042
    _,power=exact_power(cap2+1,lo,hi,bits)
    assert 2*power+(1<<GUARD)<(1<<(bits-12288))
    caps[2]=cap2
    print("deletion bounds",caps[2],caps[3],caps[4],flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        sig,tail=make_signatures(rows,d,b,m,lo,hi,0,args.scanner,Path(tmp))
    assert tail and caps[2]<tail
    def tol(r):
        value=[(((15-r)*w+8*v)*SCALE+q-1)//q+r for w,v in costs]
        assert len(value)>=2 and all(t<SCALE//2 for t in value)
        return value
    chosen=np.ones(len(sig)-1,dtype=bool)
    for k,t in enumerate(tol(1)):
        residue=((sig[:-1,k]+SCALE//2)&MASK)-SCALE//2
        chosen&=np.abs(residue)<=t
    dlist=np.flatnonzero(chosen)+d+1
    for e in dlist:
        a,c=exact_power(int(e),lo,hi,bits)
        a,c=sorted((A*a,A*c))
        for a0 in range(-15,16):
            if a0:
                # a0*A/31 and a0/31 differ by an integer.
                shift=a0<<bits
                assert distance_from_integer(a+shift,c+shift,den<<bits)>14*err+residual
    print("single-unit scalar exclusions",len(dlist),flush=True)
    for r in (2,3,4):
        hits=list(mixed_matches(sig,d,caps,r,tol(r),args.program))
        print("high units",r,"compressed survivors",len(hits),flush=True)
        if hits:
            print("first unresolved",hits[:2],flush=True)
            return False
    print("Certified |P(G)| >= 2^-32768 for all covered normalized length-16 polynomials.",flush=True)
    return True


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("filters",type=Path);p.add_argument("shift",type=Path);p.add_argument("minima",type=Path)
    p.add_argument("--scanner",type=Path,default=HERE/"outlier_scan")
    p.add_argument("--program",type=Path,default=HERE/"mixed_join")
    if not check(p.parse_args()):raise SystemExit(1)

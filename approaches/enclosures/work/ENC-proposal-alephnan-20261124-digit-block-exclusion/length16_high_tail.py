"""Certified upper-tail truncation at length 16 and split exponent 461."""
import argparse
from fractions import Fraction
import hashlib
import importlib
import itertools
import json
from math import floor,ceil
import os
from pathlib import Path
import subprocess
import sys
import tempfile
HERE = Path(__file__).resolve().parent
FRONTIER = HERE.parent/"ENC-proposal-alephnan-20261124-length-frontier"
NATIVE = 1 << 104
FRONTIER_HASHES = {
    "phase.cpp": "69800e59362df3fc01cb5a2078841bc56225ae36db60799bbe25dd8acc57c967",
    "phase.py": "b6e60785bea09715f7b3592d76499c73a04a32b8aa03cd4da4022f27f61cb6ba",
    "phase_tail.py": "df39d3b3ac6de4cfb44b29f4fa3e4bd09847132db165307e743b94ba5e9a7d03",
    "certificate.json": "b9df69e7826764725f441ce1f11ad7a984948cc0925da660a0839b02d63d9953",
}


def require(condition, explanation):
    if not condition:
        raise ArithmeticError(explanation)



def create(raw, powers, split, cap, cases):
    lo,hi=powers[split]
    lines=list(map(str,raw))
    for value in powers[:split]:
        q=floor(NATIVE*value[0]/hi)
        require(q <= NATIVE*value[0]/hi <= NATIVE*value[1]/lo <= q+1,"shifted power")
        high,low=divmod(q,1<<64)
        require(high<1<<115,"native power high limb")
        lines.append(f"{high} {low}")
    for h,r,T in cases:
        # For the retained tail use the power of the first omitted offset.
        head_bound=h+ceil(NATIVE*(r*hi+T))
        # Rounding the shifted head costs h, the retained powers cost k.
        bs=[h+k+ceil(NATIVE*(T/lo+(r-k)*powers[cap+1][1])) for k in range(r+1)]
        lines.append(" ".join(map(str,(h,r,head_bound,*bs))))
    return "\n".join(lines)+"\n"


def invoke(exe,cap,split,data):
    return subprocess.run([str(exe),str(cap),str(split),"0"],input=data,text=True,
                          stdout=subprocess.PIPE,check=True).stdout


def outputs(raw,cases):
    cursor=0
    words=[]
    for ln in raw.splitlines():
        t=ln.split()
        if t[0]=="candidate":
            words.append(tuple(map(int,t[1:]))); continue
        require(t[0]=="DONE" and cursor<len(cases),"unknown native result")
        h,r,heads,n=map(int,t[1:])
        require((h,r)==cases[cursor][:2] and len(words)==n,"missing native candidates")
        yield h,r,heads,words
        cursor+=1; words=[]
    require(cursor==len(cases) and not words,"short native results")


def control(phase,exe):
    x=Fraction(2,3)
    raw=phase.rounded_powers((x,x))
    powers=[(x**i,x**i) for i in range(8)]
    cap,split=3,2
    T=Fraction(1,17)
    cases=[(3,3,T),(2,5,T)]
    data=create(raw,powers,split,cap,cases)
    for h,r,_,observed in outputs(invoke(exe,cap,split,data),cases):
        expected=set()
        for H in itertools.product(range(-h,h+1),repeat=split):
            if H[0]<=0 or sum(map(abs,H))!=h:continue
            val=sum(a*x**i for i,a in enumerate(H))
            if abs(val)>r*x**split+T:continue
            for A in itertools.product(range(-r,r+1),repeat=cap+1):
                k=sum(map(abs,A))
                if k>r:continue
                total=val/(x**split)+sum(a*x**i for i,a in enumerate(A))
                if abs(total)>T/(x**split)+(r-k)*x**(cap+1):continue
                word=tuple((i+1)*(1 if a>0 else -1) for c in (H,A)
                           for i,a in enumerate(c) for _ in range(abs(a)))
                expected.add((k,*word))
        require(expected and sorted(expected)==sorted(observed),"dense truncation regression")
        require(len({u[0] for u in expected})>=3,"dense control lacks omitted powers")
        print(f"truncation control h={h}, r={r}, {len(expected)} exact matches",flush=True)


def production(frontier,phase,intervals,exe,stored,save_raw,min_high=6):
    split,cap=461,720
    T=Fraction(1,1<<130)
    raw=phase.rounded_powers()
    sc=intervals.SCALE
    dyadic=intervals.power_bounds()
    powers=[(Fraction(a,sc),Fraction(b,sc)) for a,b in dyadic]
    src=json.loads((frontier/"certificate.json").read_text())
    m8=Fraction(int(next(r for r in src["rows"] if r["length"]==8)["minimum_interval_numerators"][0]),
                int(src["interval_denominator"]))
    require(m8>16*powers[split][1]+T,"eight or more high units can remain")
    cases=[(9,7,T),(10,6,T)]+([(11,5,T)] if min_high==5 else [])
    data=create(raw,powers,split,cap,cases)
    output=stored.read_text() if stored else invoke(exe,cap,split,data)
    if save_raw:save_raw.write_text(output)
    checked=[]
    for h,r,heads,rows in outputs(output,cases):
        retained={}
        for row in rows:
            k,*w=row
            require(0<=k<=r and len(w)==h+k,"invalid retained tail length")
            require(w[0]==1 and all(1<=abs(i)<=split for i in w[:h]) and
                    all(1<=abs(i)<=cap+1 for i in w[h:]),"invalid exponents")
            full=tuple(w[:h]+[i+(split if i>0 else -split) for i in w[h:]])
            require(all(abs(i)<abs(j) or i==j for i,j in zip(full,full[1:])),"candidate order")
            # For cap=720 the full degree can exceed the default 1024 certified powers.
            # Use the product bound G^split * sum G^offset instead.
            lo,hi=intervals.signed(w[:h],dyadic)
            a,b=intervals.signed(w[h:],dyadic)
            alo,ahi=Fraction(lo,sc),Fraction(hi,sc)
            products=[z*t for z in powers[split] for t in (Fraction(a,sc),Fraction(b,sc))]
            threshold=T+(r-k)*powers[split][1]*powers[cap+1][1]
            require(alo+min(products)>threshold or ahi+max(products)<-threshold,
                    f"unresolved truncated candidate: {row}")
            retained[k]=retained.get(k,0)+1
        checked.append({"head_length":h,"high_units":r,"heads":heads,
                        "raw_candidates":len(rows),"raw_by_retained":retained})
    return {"length":16, "first_high_exponent":split,"finite_offset_cap":cap,
            "absolute_value_bound_exponent":-130,"minimum_high_units":min_high,
            "native_input_sha256":hashlib.sha256(data.encode()).hexdigest(),"cases":checked}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--frontier",type=Path,default=FRONTIER)
    p.add_argument("--exe",type=Path)
    p.add_argument("--stored-output",type=Path)
    p.add_argument("--save-output",type=Path)
    p.add_argument("--prepare-only",action="store_true")

    args=p.parse_args()
    frontier=args.frontier.resolve()
    for name,digest in FRONTIER_HASHES.items():
        require(hashlib.sha256((frontier/name).read_bytes()).hexdigest()==digest,
                f"unexpected predecessor file {name}")
    sys.path.insert(0,str(frontier))
    phase=importlib.import_module("phase")
    intervals=importlib.import_module("phase_tail")
    with tempfile.TemporaryDirectory() as tmp:
        exe=args.exe.resolve() if args.exe else Path(tmp)/"l16"
        if not args.exe:
            subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20","-pthread","-I",str(frontier),
                            str(HERE/"length16_high_tail.cpp"),"-o",str(exe)],check=True)
        control(phase,exe)
        if args.prepare_only:return
        result=production(frontier,phase,intervals,exe,args.stored_output,args.save_output,5)
    out=json.dumps(result,indent=2)+"\n"
    print(out)
    require(result==json.loads((HERE/"length16_high_tail.json").read_text()),
            "native proof record differs from the saved result")


if __name__=="__main__":
    main()

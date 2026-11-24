"""Independently enumerate the full degree-441 core and check the primary ledger."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[3]))
from shared.catalan import enclosure

S=10**17
F=10**48
D=441


def inputs():
    # Tighter decimal endpoints checked from ENC-0001, then DIRECT rational
    # powers. The sorted-pair engine gets a nearest integer, not a lower anchor.
    lower, upper = enclosure(210)
    den = 10**60
    a=(lower*den).__floor__(); b=(upper*den).__ceil__()
    u=v=d=1
    anchors=[]; tight=[]
    for _ in range(D+1):
        z=(2*S*u+d)//(2*d)
        if not (2*S*u>=(2*z-1)*d and 2*S*v<=(2*z+1)*d):
            raise ValueError("no shared certified nearest anchor at this power")
        anchors.append(z)
        tight.append((F*u//d,-((-F*v)//d)))
        u*=a; v*=b; d*=den
    return anchors,tight


def calculate():
    anchors,tight=inputs()
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/("check.exe" if os.name=="nt" else "check")
        subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++17","-Wall","-Wextra",
            "-Wpedantic",str(HERE/"crosscheck.cpp"),"-o",str(exe)],check=True)
        raw=subprocess.run([str(exe)], input="\n".join(map(str,anchors))+"\n", text=True,
                           capture_output=True,check=True).stdout.splitlines()
    footer=raw.pop().split()
    if len(footer)!=4 or footer[0]!="END" or int(footer[3])!=len(raw):
        raise ValueError("incomplete alternate replay")
    direct={}
    for line in raw:
        fields=line.split()
        if fields[0]!="H" or len(fields)%2!=1: raise ValueError("bad record")
        terms=tuple(zip(map(int,fields[1::2]),map(int,fields[2::2])))
        if not (terms[0][0]==0 and terms[0][1]>0 and all(
                0<=e<f<=D and v!=0 for (e,_),(f,v) in zip(terms,terms[1:]))
                and sum(abs(v) for _,v in terms)==10):
            raise ValueError("noncanonical or wrong length")
        if terms in direct or abs(sum(v*anchors[e] for e,v in terms))>10:
            raise ValueError("duplicate or outside alternate band")
        lo=sum(v*tight[e][0 if v>0 else 1] for e,v in terms)
        hi=sum(v*tight[e][1 if v>0 else 0] for e,v in terms)
        if lo<=0<=hi: raise ArithmeticError(("unresolved",terms,lo,hi))
        direct[terms]=(lo,hi)
    # Only after independent enumeration and direct evaluation do we load
    # the first program's definitions to compare EVERY primary coarse survivor.
    import replay as primary
    _,coarse=primary.power_tables(enclosure(180),D)
    W=max(h-l for l,h in coarse)
    # A primary anchor of magnitude <=10W implies |Q(G)|<=20W/S_primary.
    # With nearest alternate error <=5, its integer anchor has magnitude <=10.
    if not (Fraction(20*W*S,primary.S)+5<11):
        raise ValueError("alternate threshold cannot certify primary coverage")
    recovered={cs for cs in direct if abs(sum(v*coarse[e][0] for e,v in cs))<=10*W}
    saved=[json.loads(l) for l in (HERE/"survivors.jsonl").read_text(encoding="utf-8").splitlines()]
    expected={tuple(map(tuple,w["coefficients"])):tuple(map(int,w["value_numerators"]))
              for w in saved if w["length"]==10}
    if recovered!=set(expected): raise ArithmeticError("different primary candidate set")
    for cs,(lo,hi) in expected.items():
        if not lo<=direct[cs][0]<=direct[cs][1]<=hi:
            raise ArithmeticError("interval inconsistency")
    def mag(v): return max(0,v[0],-v[1]),max(-v[0],v[1])
    order=sorted(direct,key=lambda cs:mag(direct[cs])[1])
    best,*others=order
    gap=mag(direct[best]); second=min(mag(direct[cs])[0] for cs in others)
    if not (gap[1]<second and gap[1]*S<6*F):
        raise ArithmeticError("second enumeration could not separate the witness")
    saved_w=json.loads((HERE/"certificate.json").read_text(encoding="utf-8"))["isolation"]["winner"]
    if best!=tuple(map(tuple,saved_w["coefficients"])): raise ArithmeticError("winner mismatch")
    return dict(scale=str(S), nearest_error_per_unit="1/2", band=10, degree=D,
                whole_coefficient_prefixes=int(footer[1]), sorted_range_lookups=int(footer[2]),
                alternate_survivors=len(direct), primary_survivors_recovered=len(recovered),
                by_constant=dict(sorted(Counter(str(cs[0][1]) for cs in direct).items())),
                distinct_suffix_records=sum(2*D*(D-1)*(r-1) for r in range(2,10)),
                all_nonzero=True, surviving_coefficients_sha256=sha256(
                    json.dumps(sorted(direct),separators=(",",":")).encode("ascii")).hexdigest(),
                winning_direct_abs_interval_numerators=list(map(str,gap)),
                other_direct_abs_lower_numerator=str(second))


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--emit",action="store_true")
    args=ap.parse_args(); actual=calculate()
    if args.emit: print(json.dumps(actual,indent=2))
    elif actual!=json.loads((HERE/"crosscheck.json").read_text(encoding="utf-8")):
        raise SystemExit("alternate checker differs from saved output")
    else:
        print(f"PASS: {actual['alternate_survivors']} alternate survivors; independently recovered "
              f"all {actual['primary_survivors_recovered']} primary length-ten survivors and isolated the same witness.")

"""Reproduce the length-14 four-high-unit extension using the component search."""
import argparse
from fractions import Fraction
import importlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE=Path(__file__).resolve().parent


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--components",type=Path,default=HERE,
                        help="directory containing the length-15 component solver")
    parser.add_argument("--frontier",type=Path,default=HERE.parent/"ENC-proposal-alephnan-20261124-length-frontier")
    parser.add_argument("--stored-output",type=Path,help="repeat only the candidate interval checks")
    args=parser.parse_args()
    components=args.components.resolve()
    sys.path.insert(0,str(components))
    core=importlib.import_module("length15_components")
    frontier=args.frontier.resolve()
    core.pinned(frontier,core.FRONTIER_HASHES)
    sys.path.insert(0,str(frontier))
    phase=importlib.import_module("phase")
    intervals=importlib.import_module("phase_tail")
    raw,dyadic,powers,winner,minimum=core.inputs(frontier,phase,intervals)
    preceding=json.loads((components/"length15_components.json").read_text())["stages"]["length14"]
    core.require(tuple(preceding["minimum_word"])==winner and
                 tuple(map(int,preceding["minimum_absolute_numerators"]))==minimum
                 and preceding["threshold_exponent"]==-98 and preceding["degree_cap"]==615,
                 "different predecessor component")
    T=Fraction(1,1<<98)
    cases=[(10,4,T)]
    data=core.create_input(raw,powers,256,cases)
    with tempfile.TemporaryDirectory() as tmp:
        if args.stored_output:
            output=args.stored_output.read_text()
        else:
            exe=Path(tmp)/"length14_four"
            subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20","-pthread","-I",str(frontier),
                            str(components/"length15_components.cpp"),"-o",str(exe)],check=True)
            core.control(phase,exe,False)
            output=core.evaluate(exe,358,256,data,False)
    body=list(core.outputs(output,cases))
    h,r,heads,words=body[0]
    accepted=[]
    for word in words:
        core.require(len(word)==14,"invalid native word length")
        canonical=core.raw_word(word,h,615)
        lo,hi=intervals.magnitude(intervals.signed(canonical,dyadic))
        core.require(lo>minimum[1],"new four-high word changes the minimum")
        if Fraction(hi,intervals.SCALE)<=T:
            accepted.append({"word":list(canonical),"numerators":[str(lo),str(hi)]})
        else:
            core.require(Fraction(lo,intervals.SCALE)>T,"uncertain band boundary")
    lower=Fraction(minimum[0],intervals.SCALE)
    target=Fraction(1,1<<200)
    cap3=next(j for j,v in enumerate(powers) if 3*v[1]+target<lower)-1
    record={"length":14,"search_degree_cap":615,"high_exponents_begin":257,"high_units":r,
            "threshold_exponent":-98,"head_length":h,"heads":heads,"raw_candidates":len(words),
            "in_band":accepted,"length17_third_exponent_cap_with_7_high_units_at_minus200":cap3}
    expected=json.loads((HERE/"length14_four.json").read_text())
    core.require(record==expected,"fresh four-high calculation differs")
    print(f"Verified all {heads:,} low heads with four high units still required and the third-exponent cap {cap3}.")


if __name__=="__main__":
    main()

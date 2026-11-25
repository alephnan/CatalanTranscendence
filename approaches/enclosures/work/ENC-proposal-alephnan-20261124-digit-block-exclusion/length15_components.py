"""Reproduce the short-degree fallback checks for the length-15 digit-dual certificate."""
import argparse
from fractions import Fraction
import importlib
import hashlib
import itertools
import json
from math import ceil, floor
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
FRONTIER = HERE.parent/"ENC-proposal-alephnan-20261124-length-frontier"
DIGIT_BLOCK = HERE if (HERE/"p256-v.txt").exists() else HERE.parent/"ENC-proposal-alephnan-20261124-digit-block-exclusion"
NATIVE = 1 << 104
HEAD = 1 << 88
SHIFT = 16
MARGIN = Fraction(1, 1 << 112)
TARGET = Fraction(1, 1 << 200)


def require(test, explanation):
    if not test:
        raise ArithmeticError(explanation)


def create_input(raw, powers, low_cap, cases):
    base = low_cap + 1
    lower, upper = powers[base]
    centers = []
    for exponent in range(low_cap+1):
        a,b = powers[exponent]
        coefficient = floor(HEAD*a/upper)
        require(coefficient <= HEAD*a/upper <= HEAD*b/lower <= coefficient+1,
                "shifted power failed its integer enclosure")
        centers.append(coefficient)
    require(max(centers)*max(h for h,_,_ in cases) < 1 << 126,
            "shifted integer center exceeds the native signed range")
    lines = list(map(str, raw))+list(map(str,centers))
    for h,r,epsilon in cases:
        head_bound = h + ceil(NATIVE*(r*upper+epsilon))
        tail_bound = h*(1 << SHIFT) + r + ceil(NATIVE*epsilon/lower)
        lines.append(f"{h} {r} {head_bound} {tail_bound}")
    return "\n".join(lines)+"\n"


def outputs(data, cases):
    chunk = []
    cursor = 0
    for line in data.splitlines():
        tags = line.split()
        if tags[0] == "candidate":
            chunk.append(tuple(map(int,tags[1:])))
            continue
        require(tags[0] == "DONE" and cursor < len(cases), "unexpected native row")
        h,r,heads,n = map(int,tags[1:])
        require((h,r) == cases[cursor][:2] and n == len(chunk), "incomplete native candidate list")
        yield h,r,heads,chunk
        cursor += 1
        chunk = []
    require(cursor == len(cases) and not chunk, "incomplete native case coverage")


def evaluate(exe, high_cap, low_cap, data, five=True):
    process=subprocess.run([str(exe),str(high_cap),str(low_cap),str(SHIFT),str(int(five))],
                           input=data,text=True,stdout=subprocess.PIPE,check=True)
    return process.stdout


def control(phase, exe, five=True):
    x = Fraction(2,3)
    ordinary = phase.rounded_powers((x,x))
    powers = [(x**e,x**e) for e in range(7)]
    cases = [(h,r,Fraction(1,5)) for h,r in ((3,2),(2,3),(4,2),(1,4),(3,5))]
    data = create_input(ordinary,powers,2,cases)
    for h,r,_,words in outputs(evaluate(exe,3,2,data,five),cases):
        expected = set()
        for low in itertools.product(range(-h,h+1),repeat=3):
            if low[0] <= 0 or sum(map(abs,low)) != h:
                continue
            for high in itertools.product(range(-r,r+1),repeat=4):
                if sum(map(abs,high)) != r:
                    continue
                value = sum(a*x**e for e,a in enumerate(low+high))
                if abs(value) <= Fraction(1,5):
                    word = tuple((e+1)*(1 if a>0 else -1) for block in (low,high)
                                 for e,a in enumerate(block) for _ in range(abs(a)))
                    expected.add(word)
        require(bool(expected) and sorted(expected) == sorted(words),
                "independent dense control disagrees with the two-part search")
        print(f"control h={h}, r={r}: {len(words)} exact rational matches",flush=True)


FRONTIER_HASHES = {
    "phase.cpp": "69800e59362df3fc01cb5a2078841bc56225ae36db60799bbe25dd8acc57c967",
    "phase.py": "b6e60785bea09715f7b3592d76499c73a04a32b8aa03cd4da4022f27f61cb6ba",
    "phase_tail.py": "df39d3b3ac6de4cfb44b29f4fa3e4bd09847132db165307e743b94ba5e9a7d03",
    "certificate.json": "b9df69e7826764725f441ce1f11ad7a984948cc0925da660a0839b02d63d9953",
    "phase_tail_wide.json": "0f0c7dde9ab9e77eaaeeda64eed37ba17b5c5188f0ee43db8a3d7a6684e6c77c",
}

DIGIT_HASHES = {
    "p256-v.txt": "8edd3d73a3e516169ee95352e96680711d32516568184cbf7372919c42863875",
    "multi_outlier.py": "07d2cb294f2a9d25702e5e9d5ac349caf6c8da148649e4a14838afb2b3e8891c",
    "outlier.py": "d8db42b385a02f051b6eaa0c8ec8aa08d993bb91aaee02bada5bc9a4c37248fc",
    "codec.py": "711e8127eec014a78b8f7e7e84a874572954e389f868583b290697bd048aed00",
}


def pinned(path, hashes):
    for name,digest in hashes.items():
        require(hashlib.sha256((path/name).read_bytes()).hexdigest()==digest,
                f"{name} differs from the pinned predecessor")


def inputs(frontier, phase, intervals):
    ordinary = phase.rounded_powers()
    dyadic = intervals.power_bounds()
    den = intervals.SCALE
    powers = [(Fraction(a,den),Fraction(b,den)) for a,b in dyadic]
    certificate = json.loads((frontier/"certificate.json").read_text())
    minima = {r["length"]:Fraction(int(r["minimum_interval_numerators"][0]),
                                   int(certificate["interval_denominator"])) for r in certificate["rows"]}
    tail = json.loads((frontier/"phase_tail_wide.json").read_text())
    record = tail["high_degree_minimum"]
    winner = tuple(record["signed_exponent_plus_one"])
    minimum = tuple(map(int,record["absolute_interval_numerators"]))
    require(int(tail["residual_denominator"])==den and record["minimum_degree"]==616,
            "unexpected length-14 high-degree range")
    require(intervals.magnitude(intervals.signed(winner,dyadic))==minimum and
            sum(abs(w)>257 for w in winner)>=5,"invalid degree-736 component witness")
    require(Fraction(minimum[1],den)<Fraction(1,1<<98),"length-14 band too narrow")
    require(minima[5]>15*powers[257][1]+Fraction(1,1<<98),"five-unit head could be cancelled")
    require(powers[780][1]+Fraction(1,1<<107)<Fraction(minimum[0],den),
            "length-15 leading-degree bound failed")
    caps = {j:next(e for e,(_,b) in enumerate(powers) if j*b+TARGET<minima[15-j])-1
            for j in range(2,7)}
    require(list(caps.values())==[744,663,614,563,461],"length-15 deletion caps differ")
    return ordinary,dyadic,powers,winner,minimum


def raw_word(compact,h,cap):
    require(all(1<=abs(w)<=257 for w in compact[:h]),"invalid low exponent")
    require(all(1<=abs(w)<=cap-256 for w in compact[h:]),"invalid high offset")
    word=tuple(compact[:h])+tuple(w+(257 if w>0 else -257) for w in compact[h:])
    require(word[0]==1 and all(abs(a)<abs(b) or a==b for a,b in zip(word,word[1:])),
            "noncanonical candidate")
    return word


def real_search(frontier,phase,intervals,exe,sharp=False,read_native=None):
    ordinary,dyadic,powers,winner14,minimum14=inputs(frontier,phase,intervals)
    den=intervals.SCALE
    stages=[(14,98,615,(7,8,6,5),False,"length14"),
            (15,200,884,(9,8,7),True,"length15_gap")]
    if sharp:
        stages.append((15,107,779,(9,8,7,6),False,"length15_sharp"))
    result={}
    for length,bits,cap,counts,five,name in stages:
        T=Fraction(1,1<<bits)
        cases=[(length-r,r,T) for r in counts]
        data=create_input(ordinary,powers,256,cases)
        raw=read_native(name) if read_native else evaluate(exe,cap-257,256,data,five)
        hits=[]
        rows={}
        for h,r,heads,words in outputs(raw,cases):
            rows[str(r)]={"heads":heads,"raw":len(words)}
            for compact in words:
                require(len(compact)==length,"invalid native length")
                word=raw_word(compact,h,cap)
                lo,hi=intervals.magnitude(intervals.signed(word,dyadic))
                if Fraction(hi,den)<=T:
                    hits.append(((lo,hi),word))
                else:
                    require(Fraction(lo,den)>T,"inconclusive band boundary")
        hits.sort()
        require(len(hits)==len({w for _,w in hits}),"repeated word")
        block={"degree_cap":cap,"threshold_exponent":-bits,"counts":rows,
               "native_input_sha256":hashlib.sha256(data.encode()).hexdigest(),
               "band_words":[{"word":list(w),"absolute_numerators":[str(a),str(b)]}
                             for (a,b),w in hits]}
        if name=="length14":
            require(all(lo>minimum14[1] for (lo,_),_ in hits),"lower-degree competitor")
            block["minimum_word"]=list(winner14)
            block["minimum_absolute_numerators"]=list(map(str,minimum14))
        elif name=="length15_gap":
            require(not hits,"positive length-15 gap fails")
        else:
            require(winner14+(780,) in {w for _,w in hits},"extension positive control missing")
            (lo,hi),w=hits[0]
            require(all(a>hi for (a,_),_ in hits[1:]),"length-15 minimum does not separate")
            block["minimum_word"]=list(w)
            block["minimum_absolute_numerators"]=[str(lo),str(hi)]
        result[name]=block
    return {"residual_denominator":str(den),"stages":result}


def residue_search(dual,frontier,work):
    compiler=os.environ.get("CXX","c++")
    py=[sys.executable,"-B"]
    def run(*cmd):
        subprocess.run(list(map(str,cmd)),cwd=work,check=True)
    scanner=work/"outlier_scan"
    join=work/"wide_join"
    run(compiler,"-O3","-std=c++17",dual/"outlier_scan.cpp","-lgmpxx","-lgmp","-o",scanner)
    run(compiler,"-O3","-std=c++17",dual/"wide_join.cpp","-o",join)
    run(*py,dual/"generate_blocks.py",256,256,48,"--binary-split","--output",work)
    matrix=work/"p256.red"
    run(*py,dual/"codec.py","unpack",work/"gpow-r256-b256-m48.json",dual/"p256-v.txt","--output",matrix)
    run(*py,dual/"outlier.py",matrix,256,256,48,"--scanner",scanner)
    common=py+[dual/"multi_outlier.py",matrix,256,256,48,"--length",15,
               "--scanner",scanner,"--wide-program",join,"--bucket-four"]
    run(*common,"--minima",frontier/"certificate.json","--at-most",5)
    # The stronger leading cap 779 follows from the real length-14 component.
    # The filed six-unit join used the admissible larger cap 884.
    run(*common,"--caps",884,744,663,614,563,461,256)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--frontier",type=Path,default=FRONTIER)
    p.add_argument("--digit-block",type=Path,default=DIGIT_BLOCK)
    p.add_argument("--part",choices=("all","real","residues","control"),default="all")
    expected=json.loads((HERE/"length15_components.json").read_text())
    if "length15_sharp" in expected["stages"]:
        p.add_argument("--sharp",action="store_true",help="add the wider length-15 component enumeration")
    p.set_defaults(sharp=False)
    args=p.parse_args()
    frontier=args.frontier.resolve()
    dual=args.digit_block.resolve()
    pinned(frontier,FRONTIER_HASHES)
    sys.path.insert(0,str(frontier))
    phase=importlib.import_module("phase")
    intervals=importlib.import_module("phase_tail")
    with tempfile.TemporaryDirectory(prefix="catalan-length15-components-") as tmp:
        work=Path(tmp)
        if args.part in ("all","real","control"):
            exe=work/"component_search"
            subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20","-pthread","-I",str(frontier),
                            str(HERE/"length15_components.cpp"),"-o",str(exe)],check=True)
            control(phase,exe,False)
            control(phase,exe,True)
            if args.part=="control":return
            got=real_search(frontier,phase,intervals,exe,args.sharp)
            if not args.sharp:
                expected["stages"].pop("length15_sharp",None)
            require(got==expected,"fresh interval searches differ from the saved record")
            print("Verified every real component in the requested precision bands.",flush=True)
        if args.part in ("all","residues"):
            pinned(dual,DIGIT_HASHES)
            inputs(frontier,phase,intervals)
            residue_search(dual,frontier,work)
            print("Verified the unbounded cases through five high units and the restricted six-unit join.")


if __name__=="__main__":
    main()

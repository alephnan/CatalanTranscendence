"""Verify the large-exponent complements against the length-frontier inputs."""
import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from fractions import Fraction

HERE = Path(__file__).resolve().parent
PROJECT_FRONTIER = Path("approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier")
GRID = 1 << 104
SAFETY_BITS = 200
PINNED_INPUTS = {
    "phase.py": "b6e60785bea09715f7b3592d76499c73a04a32b8aa03cd4da4022f27f61cb6ba",
    "phase.cpp": "69800e59362df3fc01cb5a2078841bc56225ae36db60799bbe25dd8acc57c967",
    "phase_tail.py": "df39d3b3ac6de4cfb44b29f4fa3e4bd09847132db165307e743b94ba5e9a7d03",
    "certificate.json": "b9df69e7826764725f441ce1f11ad7a984948cc0925da660a0839b02d63d9953",
}
EXPECTED_HEADS = "87d9427e14eb8601375c65c0e3db18c51ada9065401e9928703c8fc1e41709ad"


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def run_search(exe, powers, mode, cap, queries):
    header = "\n".join(map(str, powers))+"\n"
    lines = [f"{index} {length} {1 if center>=0 else -1} {abs(center)} {bound}"
             for index, length, center, bound in queries]
    completed = subprocess.run([str(exe), mode, str(cap)], input=header+"\n".join(lines)+"\n",
                               text=True, stdout=subprocess.PIPE, check=True)
    rows = [tuple(map(int,line.split())) for line in completed.stdout.splitlines()]
    require(len(set(rows)) == len(rows), "repeated candidate")
    return rows


def length_fifteen(core, source, powers):
    scale = core.SCALE
    rows = {r["length"]:r for r in source["rows"]}
    denominator = int(source["interval_denominator"])
    minimum9 = int(rows[9]["minimum_interval_numerators"][0])
    slack = scale >> SAFETY_BITS
    majorant = 6*powers[461][1]+slack
    g_lower = powers[1][0]
    require(rows[9]["core_degree"] == 406 and rows[9]["threshold_exponent"] == -55,
            "unexpected length-nine band")
    require(majorant < scale//(1<<55) and powers[407][0] > 2*majorant,
            "head cutoff or appended exponent")
    require(majorant*(scale-g_lower) < (scale+g_lower)*(scale//(1<<60)),
            "nearest power does not reach the length-ten band")
    require(rows[10]["threshold_exponent"] == -60 and
            len(rows[10]["all_candidates"]) == rows[10]["in_band_candidates"] == 27,
            "length-ten band incomplete")
    require(minimum9*scale > denominator*(slack+max(5*powers[461][1]+powers[467][1],6*powers[462][1])),
            "six-tail magnitude or support cutoff")
    heads = {core.word_from_record(rec)[:-1] for rec in rows[10]["all_candidates"]}
    heads = sorted(h for h in heads if core.magnitude(core.signed(h,powers))[0] <= majorant)
    tails = [word for word in itertools.combinations_with_replacement(range(461,467),6)
             if word[0]==461 and (slack+sum(powers[e][1] for e in word))*denominator>=minimum9*scale]
    best = scale
    for head in heads:
        a,b = core.magnitude(core.signed(head,powers))
        for tail in tails:
            lo = sum(powers[e][0] for e in tail)
            hi = sum(powers[e][1] for e in tail)
            best = min(best,max(a-hi,lo-b))
    require(best*10**24>9750*scale, "six-tail gap")
    print(f"length15 d460: {len(heads)} heads, {len(tails)} tails, {len(heads)*len(tails)} comparisons; gap > 9.75e-21",flush=True)


def dense_control(phase, exe):
    x = Fraction(2,3)
    powers = phase.rounded_powers((x,x))
    cap = 3
    # Positive, negative, and zero centers all have genuine matching words.
    queries = [(0,5,0,6), (1,3,GRID//3,4), (2,3,-GRID//3,4)]
    for mode in ("head","tail"):
        expected=set()
        for index, count, center, bound in queries:
            for coeff in itertools.product(range(-count,count+1), repeat=cap+1):
                if sum(map(abs,coeff))!=count or (mode=="head" and coeff[0]<=0):
                    continue
                total = (0 if mode=="head" else center)+sum(c*powers[32+i] for i,c in enumerate(coeff))
                if abs(total)<=bound:
                    word=tuple((i+1)*(1 if c>0 else -1) for i,c in enumerate(coeff) for _ in range(abs(c)))
                    expected.add((index,*word))
        observed=set(run_search(exe,powers,mode,cap,queries))
        require(observed==expected and observed,"dense control at x=2/3")
        if mode=="tail":
            require({r[0] for r in observed}=={0,1,2},"missing signed-center control")
    print("Both rational dense controls passed, including genuine signed matches.", flush=True)


def length_fourteen(core, phase, source, exe, cache, mode):
    powers = core.power_bounds()
    raw = phase.rounded_powers()
    scale = core.SCALE
    lower257,upper257 = powers[257]
    source_scale = int(source["interval_denominator"])
    minimum5 = int(next(r for r in source["rows"] if r["length"]==5)["minimum_interval_numerators"][0])
    require(minimum5*scale > source_scale*(14*upper257+(scale>>SAFETY_BITS)), "nine or more high units")
    if not cache or not cache.exists() or mode=="heads":
        rows = run_search(exe,raw,"head",256,[(k,14-k,0,((k*upper257*GRID)//scale)+14-k+1)
                                             for k in (7,8)])
        heads = []
        for k,*word in rows:
            require(len(word)==14-k, "invalid head length")
            signed = core.signed(word,powers)
            if core.magnitude(signed)[0] <= k*upper257+(scale>>SAFETY_BITS):
                heads.append([k,word])
        heads.sort()
        if cache: cache.write_text(json.dumps(heads,separators=(",",":"))+"\n")
    else:
        heads=json.loads(cache.read_text())
    for k in (7,8):
        selected=[q for n,q in heads if n==k]
        print(f"length14 d256: {len(selected)} heads for {k} high units",flush=True)
    digest=hashlib.sha256(json.dumps(heads,separators=(",",":")).encode()).hexdigest()
    require(digest==EXPECTED_HEADS,"unexpected complete low-head list")
    print("head digest",digest,flush=True)
    if mode=="heads": return
    queries=[]
    for i,(k,h) in enumerate(heads):
        lo,hi=core.signed(h,powers)
        lower=min(Fraction(GRID*lo,lower257),Fraction(GRID*lo,upper257))
        upper=max(Fraction(GRID*hi,lower257),Fraction(GRID*hi,upper257))
        a,b=lower//1,-((-upper)//1)
        center=(a+b)//2
        require((scale>>SAFETY_BITS)*GRID < lower257, "quotient margin exceeds one grid unit")
        queries.append((i,k,center,k+max(center-a,b-center)+1))
    candidates=run_search(exe,raw,"tail",694-257,queries)
    for i,*word in candidates:
        k,h=heads[i]
        require(len(word)==k and all(1<=abs(e)<=438 for e in word),"invalid tail")
        full=h+[e+257 if e>0 else e-257 for e in word]
        require(core.magnitude(core.signed(full,powers))[0]>(scale>>SAFETY_BITS),"uncertain length14 candidate")
    print(f"length14 d256: {len(candidates)} residual interval candidates, none within 2^-200.",flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier",type=Path,default=PROJECT_FRONTIER)
    parser.add_argument("--mode",choices=("all","heads","length15"),default="all")
    parser.add_argument("--head-cache",type=Path,help="optional resumable low-head file")
    parser.add_argument("--exe",type=Path,help="optional prebuilt upper_tail.cpp executable")
    args=parser.parse_args()
    frontier=args.frontier.resolve()
    for name, expected in PINNED_INPUTS.items():
        require(hashlib.sha256((frontier/name).read_bytes()).hexdigest()==expected,
                "unexpected pinned length-frontier input: "+name)
    sys.path.insert(0,str(frontier))
    import phase
    import phase_tail
    source=json.loads((frontier/"certificate.json").read_text())
    if args.mode!="heads":length_fifteen(phase_tail,source,phase_tail.power_bounds())
    if args.mode=="length15": return
    with tempfile.TemporaryDirectory() as tmp:
        exe=args.exe or Path(tmp)/"upper_tail"
        if args.exe is None:
            subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20","-pthread","-I",str(frontier),
                            str(HERE/"upper_tail.cpp"),"-o",str(exe)],check=True)
        dense_control(phase,exe.resolve())
        length_fourteen(phase_tail,phase,source,exe.resolve(),args.head_cache,args.mode)

if __name__=="__main__":
    main()

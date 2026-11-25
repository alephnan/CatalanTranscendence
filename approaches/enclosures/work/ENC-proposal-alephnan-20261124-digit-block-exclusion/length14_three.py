"""Check the three-high-unit length-14 component from finite signed integer triples."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import hashlib
import importlib
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE=Path(__file__).resolve().parent
PARTS=512
RADIUS=78
COUNTS_HEADER="partition\tinteger_heads\tbitmap_passes\traw\tmatching_word_digest\n"


def count_line(entry):
    words=entry["raw"]
    digest=hashlib.sha256(json.dumps(sorted(words),separators=(",",":")).encode()).hexdigest() if words else "-"
    return f"{entry['shard']}\t{entry['head_centers']}\t{entry['filter_passes']}\t{len(words)}\t{digest}\n"



def need(check,explanation):
    if not check:
        raise ArithmeticError(explanation)


def decode(lines):
    end=lines[-1].split()
    need(end[0]=="DONE","incomplete integer partition")
    shard,total,heads,passes,n=map(int,end[1:])
    words=[]
    for line in lines[:-1]:
        fields=line.split()
        need(fields[0]=="candidate","unexpected native output")
        words.append(tuple(map(int,fields[1:])))
    need(len(words)==n,"missing native word")
    return {"shard":shard,"of":total,"head_centers":heads,"filter_passes":passes,"raw":words}


def dense(phase,exe):
    raw=phase.rounded_powers((Fraction(2,3),Fraction(2,3)))
    header="\n".join(map(str,raw))+"\n"
    for h,bound in ((4,3),(7,2),(7,4)):
        expected=set()
        endpoint=False
        for H in itertools.product(range(-h,h+1),repeat=3):
            if H[0]<=0 or sum(map(abs,H))!=h:
                continue
            for V in itertools.product(range(-3,4),repeat=3):
                if sum(map(abs,V))!=3:
                    continue
                value=sum(a*raw[32+i] for i,a in enumerate(H+V))
                if abs(value)>bound:
                    continue
                word=tuple((i+1)*(1 if c>0 else -1) for i,c in enumerate(H+V) for _ in range(abs(c)))
                expected.add(word)
                endpoint |= abs(value)==bound
        need(bool(expected) and endpoint,"missing exact endpoint control")
        data=header+"".join(f"{i} 7\n" for i in range(7))
        process=subprocess.run([str(exe),"5","3",str(h),str(bound)],input=data,
                               text=True,stdout=subprocess.PIPE,check=True)
        rows=[]
        lines=[]
        for line in process.stdout.splitlines():
            lines.append(line)
            if line.startswith("DONE "):
                rows.append(decode(lines))
                lines=[]
        need(not lines and [r["shard"] for r in rows]==list(range(7)),"incomplete dense partition set")
        need(sorted(expected)==sorted(w for r in rows for w in r["raw"]),"dense reference disagrees")
        print(f"Dense h={h}, integer radius {bound}: {len(expected)} exact matches.",flush=True)


def enumerate_parts(exe,header,folder,workers,source,requested):
    folder.mkdir(parents=True,exist_ok=True)
    signature=hashlib.sha256(source.read_bytes()+header.encode()+b"615,257,11,78,512").hexdigest()
    todo=[]
    for i in requested:
        dst=folder/f"{i}.json"
        if dst.exists():
            entry=json.loads(dst.read_text())
            need(entry.get("signature")==signature and entry["shard"]==i and entry["of"]==PARTS,
                 f"journal partition {i} belongs to another input")
        else:
            todo.append(i)
    todo.sort(key=lambda i:(i%64,i//64))
    def worker(indices):
        if not indices:
            return
        with subprocess.Popen([str(exe),"615","257","11",str(RADIUS)],
                              stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
            proc.stdin.write(header+"".join(f"{i} {PARTS}\n" for i in indices))
            proc.stdin.close()
            complete=0
            lines=[]
            for line in proc.stdout:
                lines.append(line)
                if not line.startswith("DONE "):
                    continue
                entry=decode(lines)
                i=entry["shard"]
                need(complete<len(indices) and i==indices[complete] and entry["of"]==PARTS,
                     "wrong native partition")
                entry["signature"]=signature
                dst=folder/f"{i}.json"
                with tempfile.NamedTemporaryFile(mode="w",dir=folder,prefix=f"{i}-",
                                                 suffix=".pending",delete=False) as temporary:
                    temporary.write(json.dumps(entry)+"\n")
                Path(temporary.name).replace(dst)
                complete+=1
                lines=[]
            need(not lines and complete==len(indices) and proc.wait()==0,"failed native worker")
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(worker,[todo[i::workers] for i in range(workers)]))
    return [json.loads((folder/f"{i}.json").read_text()) for i in requested]


def certificate(rows,intervals,dyadic,powers,winner14,minimum14,header):
    need(len(rows)==PARTS and [r["shard"] for r in rows]==list(range(PARTS)) and
         all(r["of"]==PARTS for r in rows),"incomplete native partition set")
    inc=[(minimum14,tuple(winner14))]
    in_band=[]
    all_words=[]
    texts=[COUNTS_HEADER]
    for entry in rows:
        words=entry["raw"]
        texts.append(count_line(entry))
        for word in words:
            w=tuple(word)
            need(len(w)==14 and w[0]==1 and
                 all(abs(a)<abs(b) or a==b for a,b in zip(w,w[1:])) and
                 all(1<=abs(a)<=257 for a in w[:11]) and all(258<=abs(a)<=616 for a in w[11:]),
                 "noncanonical three-high word")
            all_words.append(w)
            mag=intervals.magnitude(intervals.signed(w,dyadic))
            if mag[1]<=intervals.SCALE>>98:
                in_band.append((mag,w)); inc.append((mag,w))
            else:
                need(mag[0]>intervals.SCALE>>98,"uncertain exact band")
    need(len(all_words)==len(set(all_words)),"repeated native word")
    inc.sort(); in_band.sort(); (lo,hi),winner=inc[0]
    need(all(a>hi for (a,_),_ in inc[1:]),"minimum intervals overlap")
    cap=next(j for j,v in enumerate(powers) if 3*v[1]+Fraction(1,1<<200)<Fraction(lo,intervals.SCALE))-1
    return {"length":14,"low_degree_cap":256,"total_degree_cap":615,"high_units":3,
            "threshold_exponent":-98,"integer_radius":RADIUS,"partitions":PARTS,
            "integer_heads":sum(r["head_centers"] for r in rows),
            "bitmap_passes":sum(r["filter_passes"] for r in rows),"raw_count":len(all_words),
            "native_power_input_sha256":hashlib.sha256(header.encode()).hexdigest(),
            "partition_counts_sha256":hashlib.sha256("".join(texts).encode()).hexdigest(),
            "raw_words_sha256":hashlib.sha256(json.dumps(sorted(all_words),separators=(",",":")).encode()).hexdigest(),
            "in_band":[{"word":list(w),"absolute_numerators":[str(a),str(b)]} for (a,b),w in in_band],
            "residual_denominator":str(intervals.SCALE),"minimum_word":list(winner),
            "minimum_absolute_numerators":[str(lo),str(hi)],
            "length17_third_exponent_cap_with_six_high_units_at_minus200":cap}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--components",type=Path,default=HERE)
    p.add_argument("--frontier",type=Path,default=HERE.parent/"ENC-proposal-alephnan-20261124-length-frontier")
    p.add_argument("--four",type=Path,help="directory containing the preceding four-high-unit record")
    p.add_argument("--workers",type=int,default=4)
    p.add_argument("--journal",type=Path,help="store completed partitions here to allow resumption")
    p.add_argument("--control-only",action="store_true")
    p.add_argument("--partition",type=int,choices=range(PARTS),metavar="0..511",
                   help="repeat one checked partition rather than the entire calculation")
    args=p.parse_args()
    need(args.workers>0,"positive worker count required")
    frontier=args.frontier.resolve();components=args.components.resolve()
    sys.path.insert(0,str(components))
    core=importlib.import_module("length15_components")
    core.pinned(frontier,core.FRONTIER_HASHES)
    sys.path.insert(0,str(frontier))
    phase=importlib.import_module("phase")
    intervals=importlib.import_module("phase_tail")
    source=HERE/"length14_three.cpp"
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/"length14_three"
        subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20","-pthread","-I",str(frontier),
                        str(source),"-o",str(exe)],check=True)
        dense(phase,exe)
        if args.control_only:return
        four=(args.four or components)/"length14_four.json"
        previous=json.loads(four.read_text())
        need(previous["length"]==14 and previous["search_degree_cap"]==615 and
             previous["high_exponents_begin"]==257 and previous["high_units"]==4 and
             previous["threshold_exponent"]==-98 and previous["raw_candidates"]==0,
             "different predecessor four-high calculation")
        raw,dyadic,powers,winner,minimum=core.inputs(frontier,phase,intervals)
        need(RADIUS==(1<<104)//(1<<98)+14,"incorrect integer envelope")
        header="\n".join(map(str,raw))+"\n"
        where=args.journal.resolve() if args.journal else Path(tmp)/"parts"
        expected=json.loads((HERE/"length14_three.json").read_text())
        counts=(HERE/"length14_three_counts.tsv").read_bytes()
        need(hashlib.sha256(counts).hexdigest()==expected["partition_counts_sha256"],"wrong counts file")
        requested=list(range(PARTS)) if args.partition is None else [args.partition]
        rows=enumerate_parts(exe,header,where,min(args.workers,len(requested)),source,requested)
        expected_lines=counts.decode().splitlines(keepends=True)
        need(len(expected_lines)==PARTS+1 and expected_lines[0]==COUNTS_HEADER,"wrong counts table")
        for entry in rows:
            need(count_line(entry)==expected_lines[entry["shard"]+1],"partition differs from the record")
        if args.partition is not None:
            print(f"Verified partition {args.partition} with {rows[0]['head_centers']:,} head centers.")
            return
        got=certificate(rows,intervals,dyadic,powers,winner,minimum,header)
        need(got==expected,"new enumeration differs")
        print(f"Verified all {PARTS} partitions and {got['integer_heads']:,} integer head centers.")

if __name__=="__main__":
    main()

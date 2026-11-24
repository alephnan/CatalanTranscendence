"""Certified two- and three-outlier sieve, paired with outlier.py for 0/1."""
import argparse
import itertools
import json
from pathlib import Path
import subprocess
import tempfile

import numpy as np

from outlier import (GUARD, HERE, PRIME, catalan_interval, center, exact_power, full_basis,
                     low_digits, modular_inverse, read_rows)

SIGNATURE_BITS = 56
SCALE = 1 << SIGNATURE_BITS
MASK = SCALE-1


def certified_caps(length, precision, cert):
    """If |P(G)|<2^-precision, bound the r-th largest unit exponent."""
    obj = json.loads(cert.read_text())
    denominator = int(obj["interval_denominator"])
    minima = {v["length"]: int(v["minimum_interval_numerators"][0])
              for v in obj["rows"]}
    bits = 512
    _, upper = catalan_interval(bits, binary_split=True)
    one = 1 << bits
    epsilon = 1 << (bits - min(bits, precision))
    power = one
    result = {}
    for degree in range(1, 2001):
        power = -((-power*upper) >> bits)
        for r in range(1, length-2):
            previous = length-r
            if (r not in result and previous in minima and
                    (r*power+epsilon)*denominator < minima[previous]*one):
                result[r] = degree-1
    return result


def signed_low_digits(degree, lo, hi, b, m):
    bits = m*b+GUARD
    low, high = exact_power(degree,lo,hi,bits)
    answer = []
    for j in range(1,m+1):
        shift = bits-j*b
        half = 1 << (shift-1)
        z = (low+half) >> shift
        assert z == (high+half) >> shift
        answer.append(center(z,1<<b))
    return answer


def extra_patterns(d, caps, r):
    """Additional high units listed from largest down; tied signs must agree."""
    if r == 2:
        yield from ((e,s,0,0) for e in range(d+1,caps[2]+1) for s in (-1,1))
    elif r == 3:
        for e in range(d+1,caps[2]+1):
            for f in range(d+1,min(e,caps[3])+1):
                for s,t in itertools.product((-1,1), repeat=2):
                    if e != f or s == t:
                        yield e,s,f,t
    else:
        raise ValueError("expected two or three high units")


def surviving_patterns(signatures, d, caps, r, tolerances, last_index, block_size=1024):
    """Yield all compressed modular matches, with exact circular endpoints."""
    e,s,f,t = np.asarray(list(extra_patterns(d,caps,r)),dtype=np.int64).T
    extras = (signatures[e-d-1]*s[:,None])
    if r == 3:
        extras += signatures[f-d-1]*t[:,None]
    extras &= MASK
    order = np.argsort(extras[:,0], kind="stable")
    e,s,f,t = e[order],s[order],f[order],t[order]
    extras = extras[order]
    key = extras[:,0]
    sorted_triple = np.concatenate([key-SCALE,key,key+SCALE])
    width = len(key)
    # Avoid excessive temporary arrays even if a row is barely below q/2.
    chunk = max(1,min(block_size,1_000_000//max(1,int(2*width*tolerances[0]/SCALE)+1)))
    for start in range(0,last_index,chunk):
        stop = min(start+chunk,last_index)
        target = (-signatures[start:stop,0]) & MASK
        left = np.searchsorted(sorted_triple,target-tolerances[0],side="left")
        right = np.searchsorted(sorted_triple,target+tolerances[0],side="right")
        count = right-left
        idx = np.repeat(np.arange(start,stop),count)
        if not idx.size:
            continue
        choices = ((np.arange(len(idx))-np.repeat(np.cumsum(count)-count,count)
                    + np.repeat(left,count)) % width)
        degree = idx+d+1
        legal = (e[choices] < degree) | ((e[choices] == degree) & (s[choices] == 1))
        idx,choices = idx[legal],choices[legal]
        for k in range(1,len(tolerances)):
            if not idx.size:
                break
            residue = (signatures[idx,k]+extras[choices,k]+SCALE//2) % SCALE-SCALE//2
            good = np.abs(residue) <= tolerances[k]
            idx,choices = idx[good],choices[good]
        for j,k in zip(idx,choices):
            terms = [(int(j)+d+1,1),(int(e[k]),int(s[k]))]
            if r == 3:
                terms.append((int(f[k]),int(t[k])))
            yield terms


def four_outlier_patterns(signatures, d, caps, tolerances):
    """Two upper and two lower units, with equal-degree signs canonical."""
    lower = [(e,s,f,t) for e in range(d+1,caps[3]+1)
             for f in range(d+1,min(e,caps[4])+1)
             for s,t in itertools.product((-1,1),repeat=2) if e!=f or s==t]
    e,s,f,t = np.asarray(lower,dtype=np.int64).T
    low_sig = (signatures[e-d-1]*s[:,None]+signatures[f-d-1]*t[:,None]) & MASK
    order = np.argsort(low_sig[:,0],kind="stable")
    e,s,f,t = e[order],s[order],f[order],t[order]
    low_sig = low_sig[order]
    key = low_sig[:,0]
    sorted_triple = np.concatenate([key-SCALE,key,key+SCALE])
    width = len(key)
    max_queries = max(1,min(65536,1_000_000//max(1,int(2*width*tolerances[0]/SCALE)+1)))
    def check(queries):
        top,second,sign = np.asarray(queries,dtype=np.int64).T
        high_sig = (signatures[top-d-1]+signatures[second-d-1]*sign[:,None]) & MASK
        target = (-high_sig[:,0]) & MASK
        left = np.searchsorted(sorted_triple,target-tolerances[0],side="left")
        right = np.searchsorted(sorted_triple,target+tolerances[0],side="right")
        count = right-left
        idx = np.repeat(np.arange(len(top)),count)
        if not len(idx):
            return
        choices = ((np.arange(len(idx))-np.repeat(np.cumsum(count)-count,count)
                    +np.repeat(left,count))%width)
        legal = (second[idx]>e[choices]) | ((second[idx]==e[choices]) & (sign[idx]==s[choices]))
        idx,choices = idx[legal],choices[legal]
        for k in range(1,len(tolerances)):
            if not len(idx):
                break
            residue = (high_sig[idx,k]+low_sig[choices,k]+SCALE//2)%SCALE-SCALE//2
            good = np.abs(residue)<=tolerances[k]
            idx,choices = idx[good],choices[good]
        for a,c in zip(idx,choices):
            yield [(int(top[a]),1),(int(second[a]),int(sign[a])),
                   (int(e[c]),int(s[c])),(int(f[c]),int(t[c]))]
    batch=[]
    for top in range(d+1,d+len(signatures)+1):
        for second in range(d+1,min(top,caps[2])+1):
            batch.append((top,second,1))
            if top!=second:
                batch.append((top,second,-1))
            if len(batch)>=max_queries:
                yield from check(batch)
                batch=[]
    if batch:
        yield from check(batch)


def wide_patterns(signatures,d,caps,r,tolerances,program,quiet=False):
    """Retrieve every 4-, 5- or 6-unit compressed match from the bucket join."""
    with tempfile.TemporaryDirectory() as directory:
        path=Path(directory)/"signatures.bin"
        np.asarray(signatures,dtype="<u8").tofile(path)
        args=[str(program),str(path),d,len(signatures),len(tolerances),r]
        args.extend(caps.get(k,0) for k in range(2,7))
        args.extend(tolerances)
        with subprocess.Popen(list(map(str,args)), stdout=subprocess.PIPE, text=True,
                              stderr=subprocess.DEVNULL if quiet else None) as process:
            for line in process.stdout:
                fields=line.split()
                assert fields[0]=="HIT" and len(fields)==1+2*r
                yield [(int(e),int(sign)) for e,sign in zip(fields[1::2],fields[2::2])]
            if process.wait()!=0:
                raise RuntimeError("wide circular join failed")


def make_signatures(rows, d,b,m,lo,hi, highest, scanner, base):
    config = base/"multi.config"
    filename = base/"multi.signatures"
    with config.open("w") as out:
        print(d,b,m,GUARD,len(rows),file=out)
        print(*(format(i,"x") for i in (lo,hi,0)),file=out)
        for row in rows:
            print(*(format(i,"x") for i in (0,*row[0][d:])),file=out)
    result = subprocess.run([str(scanner),str(config),str(filename),str(highest)],
                            capture_output=True,text=True,check=True)
    trailer = result.stdout.strip().split()
    assert trailer[0] in ("CAP","TAIL")
    exclusive = int(trailer[1])
    raw = np.fromfile(filename,dtype=np.uint8).reshape(exclusive-d-1,len(rows),7)
    sig = np.zeros(raw.shape[:2],dtype=np.int64)
    for i in reversed(range(7)):
        sig = (sig << 8) + raw[:,:,i]
    if trailer[0] == "TAIL":
        # All actual rounded digits of the top term are zero at and after
        # this exponent. One sentinel represents the entire remaining tail.
        sig = np.vstack([sig,np.zeros((1,len(rows)),dtype=np.int64)])
    print(trailer[0],exclusive,"signature columns",len(sig),flush=True)
    return sig, exclusive if trailer[0] == "TAIL" else None


def run(o):
    d,b,m = o.degree,o.block_bits,o.blocks
    q = 1 << b
    caps = certified_caps(o.length,b*m,o.minima) if o.minima else {}
    if o.caps and o.minima:
        raise ValueError("choose either verified global minima or restricted exponent caps")
    if o.caps:
        caps = {i:n for i,n in enumerate(o.caps,start=1) if n}
    if o.at_most is not None:
        caps[o.at_most+1] = min(d,caps.get(o.at_most+1,d))
    if 2 not in caps or (3 not in caps and caps[2]>d):
        raise ValueError("need bounds for second, third, and, when relevant, fourth unit")
    count = 1
    while caps.get(count+1,d+1) > d:
        count += 1
        if count > 6:
            raise ValueError("not covered by the at-most-six-outlier family")
    print("caps",caps,"maximum high units",count,flush=True)
    if count <= 1:
        return True
    rows = read_rows(o.basis,o.ambient or d,d,m,q,o.scale)
    lo,hi = catalan_interval(b*m+GUARD,binary_split=True)
    columns = low_digits(lo,hi,d,b,m)
    def bound(row,r):
        return (o.length-1-r)*max(map(abs,row[0][:d]))+7*sum(map(abs,row[0][d:]))
    # Every filter is checked independently against certified low digits.
    for row in rows:
        w,v = row[0][:d],row[0][d:]
        assert all((w[k]+sum(a*c for a,c in zip(v,column)))%q==0 for k,column in enumerate(columns))
    selected = sorted(rows,key=lambda row: bound(row,2))[:o.filters]
    assert len(selected) >= 2
    # Only digest-sized (56-bit) residues of the selected rows are streamed.
    with tempfile.TemporaryDirectory() as tmp:
        signatures,tail = make_signatures(selected,d,b,m,lo,hi,caps.get(1,0),o.scanner,Path(tmp))
        assert len(signatures) >= caps[2]-d
        if tail is not None:
            assert caps[2] < tail, "second unit must be below the full-tail sentinel"
        unresolved = []
        cache = {}
        actual_powers = {}
        for r in range(2,count+1):
            limits = [bound(row,r) for row in selected]
            tolerances = [((limit*SCALE+q-1)//q)+r for limit in limits]
            assert max(tolerances) < SCALE//2
            half = full_basis([row for row in rows if 2*bound(row,r)<q],d,m,
                              f"affine rank for {r} high units")
            inverse = None
            survivors = 0
            exclusions = [0,0,0,0]
            if r >= 5 or (r == 4 and o.bucket_four):
                patterns = wide_patterns(signatures,d,caps,r,tolerances,o.wide_program)
            elif r == 4:
                patterns = four_outlier_patterns(signatures,d,caps,tolerances)
            else:
                patterns = surviving_patterns(signatures,d,caps,r,tolerances,len(signatures))
            for terms in patterns:
                survivors += 1
                combined = [0]*m
                for degree,sign in terms:
                    if degree == tail:
                        continue
                    if degree not in cache:
                        cache[degree] = signed_low_digits(degree,lo,hi,b,m)
                    combined = [c+sign*x for c,x in zip(combined,cache[degree])]
                raw = {id(row):sum(a*c for a,c in zip(row[0][d:],combined)) for row in rows}
                if any(abs(center(raw[id(row)],q))>bound(row,r) for row in rows):
                    exclusions[0] += 1
                    continue
                if not half:
                    unresolved.append(terms)
                    continue
                if inverse is None:
                    inverse = modular_inverse([row[0] for row in half])
                rhs = np.asarray([center(raw[id(row)],q)%PRIME for row in half],dtype=np.int64)
                x = (inverse@rhs+PRIME//2)%PRIME-PRIME//2
                low_length = int(np.abs(x[:d]).sum())
                if low_length > o.length-1-r or np.max(np.abs(x[d:]))>7:
                    exclusions[1] += 1
                    continue
                # Every bounded integer solution must have these low
                # coefficients. Evaluate each possible nonzero constant.
                bits = b*m+GUARD
                low_value = high_value = 0
                for degree,coeff in [(i+1,int(a)) for i,a in enumerate(x[:d]) if a]+terms:
                    if degree not in actual_powers:
                        actual_powers[degree] = exact_power(degree,lo,hi,bits)
                    a,c = actual_powers[degree]
                    if degree == tail:
                        a=0
                    if coeff<0:
                        a,c=c,a
                    low_value += coeff*a
                    high_value += coeff*c
                allowance = o.length-r-low_length
                possible = any(low_value+(a0<<bits) < 1<<GUARD and
                               high_value+(a0<<bits) > -(1<<GUARD)
                               for a0 in range(-allowance,allowance+1) if a0)
                if possible:
                    unresolved.append(terms)
                else:
                    exclusions[2] += 1
            print("high units",r,"filtered survivors",survivors,"exclusions",exclusions,
                  "cumulative unresolved",len(unresolved),flush=True)
        if unresolved:
            print("unresolved examples",unresolved[:8],flush=True)
        return not unresolved


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("basis",type=Path)
    p.add_argument("degree",type=int)
    p.add_argument("block_bits",type=int)
    p.add_argument("blocks",type=int)
    p.add_argument("--length",type=int,choices=(14,15),default=15)
    p.add_argument("--minima",type=Path)
    p.add_argument("--caps",type=int,nargs="+", help="restricted support family; zero omits top bound")
    p.add_argument("--at-most",type=int,choices=range(2,7),help="restrict to this many high units")
    p.add_argument("--ambient",type=int)
    p.add_argument("--scale",type=int,default=32)
    p.add_argument("--filters",type=int,default=6)
    p.add_argument("--scanner",type=Path,default=HERE/"outlier_scan")
    p.add_argument("--wide-program",type=Path,default=HERE/"wide_join")
    p.add_argument("--bucket-four",action="store_true")
    o=p.parse_args()
    if not run(o):
        raise SystemExit(1)
    print("Certified all covered multiple-outlier cases at |P(G)| < 2^(-%d)." % (o.block_bits*o.blocks))

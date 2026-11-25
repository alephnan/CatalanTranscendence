"""Five or more units above degree 615 at length 17, using archived heads."""
import argparse
from fractions import Fraction
import hashlib
import json
from math import floor,ceil
from pathlib import Path
import sys

from archive_four import EXPECTED, SCALE,intervals_overlap


def multiplicity_cover(segments, end):
    points=sorted({Fraction(0),end,*[x for u,v in segments for x in (max(0,min(u,end)),max(0,min(v,end)))]})
    tests=points+[(x+y)/2 for x,y in zip(points,points[1:])]
    return min(sum(u<=x<=v for u,v in segments) for x in tests)


def run(front,rawfile):
    sys.path.insert(0,str(front))
    import phase_tail as pt
    raw=pt.power_bounds(); den=pt.SCALE
    powers=[(Fraction(a,den),Fraction(b,den)) for a,b in raw]
    scale=1<<78; band=Fraction(1,scale); T=Fraction(1,1<<145)
    s=616; cap=720
    source=json.loads((front/'certificate.json').read_text())
    table={r['length']:r for r in source['rows']}
    m10=Fraction(int(table[10]['minimum_interval_numerators'][0]),int(source['interval_denominator']))
    head_max=5*powers[s][1]+T
    assert 2*powers[580][1]+head_max<m10 and 17*powers[s][1]+T<m10
    covered=multiplicity_cover([(powers[k][1]-band,powers[k][0]+band) for k in range(580,660)],head_max)
    assert covered>=2
    archive=set()
    for ln in rawfile.read_text().splitlines():
        label,*parts=ln.split()
        assert label=='candidate'
        word=tuple(map(int,parts)); assert len(word)==13 and word[0]==1
        if pt.in_band(pt.signed(word,raw),den>>78):archive.add(word)
    serialized=''.join(' '.join(map(str,w))+'\n' for w in sorted(archive)).encode()
    assert len(archive)==4177 and hashlib.sha256(serialized).hexdigest()==EXPECTED
    h12=set()
    for w in archive:
        for i,code in enumerate(w):
            if abs(code)-1>=580:
                low=w[:i]+w[i+1:]
                if abs(low[-1])<=s:h12.add(low)
    bound11=6*powers[s][1]+T
    core=table[11]['core_degree']
    assert bound11<=Fraction(1,1<<-table[11]['threshold_exponent']) and powers[core+1][1]+bound11<m10
    h11={pt.word_from_record(p) for p in table[11]['all_candidates']}
    raw112=[]
    for a,b in powers[:cap+1]:
        value=floor(SCALE*a);assert SCALE*b<=value+1;raw112.append(value)
    print('multiplicity of certified padding cover',covered,'archived deletions',len(h12),flush=True)
    for h,r,heads in [(11,6,h11),(12,5,h12)]:
        ls=[];us=[];surv=[]
        for w in sorted(heads):
            assert len(w)==h and w[0]==1 and abs(w[-1])<=s
            a,b=pt.signed(w,raw);a,b=Fraction(a,den),Fraction(b,den)
            if max(0,a,-b)>r*powers[s][1]+T:continue
            rel=[x/y for x in (a,b) for y in powers[s]]
            ls.append(floor(SCALE*min(rel)));us.append(ceil(SCALE*max(rel)));surv.append(w)
        errors=[k+ceil(SCALE*(T/powers[s][0]+(r-k)*powers[cap+1][1])) for k in range(r+1)]
        hits=0
        for w,z in zip(surv,intervals_overlap(ls,us,r,errors,raw112,cap)):
            if z:
                hits+=1
                if hits<=3:print('unresolved',w,z,flush=True)
        print('head length, high count, eligible heads, conservative survivors',h,r,len(surv),hits,flush=True)
        if hits:raise ArithmeticError('unresolved tail')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--frontier',type=Path,required=True);p.add_argument('--words',type=Path,required=True)
    args=p.parse_args();run(args.frontier.resolve(),args.words.resolve())

"""Exclude four units above 631 over any archived 13-unit head of degree at most 659."""
import argparse
from bisect import bisect_left
from fractions import Fraction
import hashlib
import itertools
from math import floor,ceil
from pathlib import Path
import sys

SCALE=1<<112
EXPECTED='e1fa9af9412ae87c4825cc02a9350f298fcdffab57c1a007c839e532845fedf1'


def intervals_overlap(center_lo,center_hi,r,threshold,p,cap):
    """A conservative integer test. The terminal pair can use any two offsets."""
    pairs=sorted(s*p[i]+t*p[j] for i in range(cap+1) for j in range(i,cap+1)
                 for s in (-1,1) for t in (-1,1) if i!=j or s==t)
    def possible(a,b,k,first):
        if k==0: return a<=0<=b
        if k==2:
            i=bisect_left(pairs,-b)
            return i<len(pairs) and pairs[i]<=-a
        for e in range(first,cap+1):
            v=p[e]
            if a>k*v or b< -k*v:break
            for u in (-v,v):
                if possible(a+u,b+u,k-1,e):return True
        return False
    for lo,hi in zip(center_lo,center_hi):
        found=[]
        for k in range(r+1):
            slack=threshold[k]
            if possible(lo-slack,hi+slack,k,0):found.append(k)
        yield found


def controls():
    rng=(Fraction(3,4),Fraction(2,3))
    examples=0
    for x in rng:
        cap=4; powers=[floor(SCALE*x**e) for e in range(cap+1)]
        centers=[sum(s*powers[e] for e,s in w) for w in itertools.combinations_with_replacement(
            [(k,s) for k in range(cap+1) for s in (-1,1)],3)]
        # Every actual one- to four-unit completion is recovered. Extra pair
        # placements and relaxed signs between levels can only add candidates.
        centers.extend([0,174,965,4*SCALE]); centers=sorted(set(centers))
        actual=[set() for _ in centers]; ix={v:i for i,v in enumerate(centers)}
        for w in itertools.product(range(-4,5),repeat=cap+1):
            k=sum(map(abs,w))
            if k>4:continue
            z=-sum(c*e for c,e in zip(w,powers))
            if z in ix:actual[ix[z]].add(k)
        for wanted,seen in zip(actual,intervals_overlap(centers,centers,4,[0]*5,powers,cap)):
            if not wanted.issubset(seen):raise ArithmeticError('missing planted tail')
            examples+=len(wanted)
    print('exact covered synthetic center/count matches',examples,flush=True)


def main(frontier,word_path):
    sys.path.insert(0,str(frontier))
    import phase_tail
    p384=phase_tail.power_bounds(); scale384=phase_tail.SCALE
    power=[(Fraction(a,scale384),Fraction(b,scale384)) for a,b in p384]
    split=632; cap=720; T=Fraction(1,1<<145)
    assert 4*power[split][1]+T < Fraction(1,1<<78)
    words=[]
    for line in word_path.read_text().splitlines():
        tag,*fields=line.split()
        if tag!='candidate':raise ValueError('unexpected record')
        w=tuple(map(int,fields))
        assert len(w)==13 and w[0]==1 and max(map(abs,w))<=660 and all(abs(a)<abs(b) or a==b for a,b in zip(w,w[1:]))
        if phase_tail.in_band(phase_tail.signed(w,p384),scale384>>78):words.append(w)
    canonical=''.join(' '.join(map(str,w))+'\n' for w in sorted(words)).encode()
    assert len(words)==len(set(words))==4177 and hashlib.sha256(canonical).hexdigest()==EXPECTED
    raw=[]
    for lower,upper in power[:cap+1]:
        v=floor(SCALE*lower)
        assert SCALE*upper<=v+1
        raw.append(v)
    lows=[]; highs=[]; retained=[]
    for w in words:
        a,b=phase_tail.signed(w,p384)
        l,u=Fraction(a,scale384),Fraction(b,scale384)
        if max(0,l,-u)>4*power[split][1]+T:continue
        quotients=[y/z for y in (l,u) for z in power[split]]
        lows.append(floor(SCALE*min(quotients)))
        highs.append(ceil(SCALE*max(quotients)))
        retained.append(w)
    errors=[k+ceil(SCALE*(T/power[split][0]+(4-k)*power[cap+1][1])) for k in range(5)]
    hits=0
    for w,ks in zip(retained,intervals_overlap(lows,highs,4,errors,raw,cap)):
        if ks:
            hits+=1
            if hits<=3:print('unresolved',w,ks,flush=True)
    print('complete archive',len(words),'eligible heads',len(retained),'conservative candidates',hits,flush=True)
    if hits:raise ArithmeticError('remaining archived head')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--frontier',type=Path,required=True)
    p.add_argument('--words',type=Path,required=True)
    args=p.parse_args()
    controls(); main(args.frontier.resolve(),args.words.resolve())

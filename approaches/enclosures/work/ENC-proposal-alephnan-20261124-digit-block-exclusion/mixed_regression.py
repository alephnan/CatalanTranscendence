"""Independent enumeration for the noncontiguous length-16 join."""
import itertools
from random import Random

import numpy as np

from compact_sixteen import mixed_matches
from multi_outlier import SCALE
from outlier import HERE,center


def regression():
    rng=Random(46116)
    d,top=3,14
    caps={2:11,3:9,4:8}
    cases=0
    matches=0
    for trial in range(24):
        sig=np.array([[rng.randrange(SCALE) for _ in range(3)]
                      for _ in range(top-d)],dtype=np.int64)
        # Plant an exact signed hit and a hit close to a modular wrap.
        sig[-1]=(-sig[5]+sig[3]-sig[1])%(SCALE)
        sig[-2]=(-sig[4]+np.array([0,1,-2]))%SCALE
        tol=([1,2,3] if trial%2 else [SCALE//3,SCALE//5,SCALE//7])
        for r in (2,3,4):
            exact=set()
            for inc in itertools.combinations_with_replacement(range(d+1,top+1),r):
                powers=inc[::-1]
                if any(powers[k-1]>caps[k] for k in range(2,r+1)):continue
                for signs0 in itertools.product((-1,1),repeat=r-1):
                    signs=(1,*signs0)
                    if any(powers[k-1]==powers[k] and signs[k-1]!=signs[k] for k in range(1,r)):
                        continue
                    terms=tuple(zip(powers,signs))
                    if all(abs(center(sum(s*int(sig[e-d-1,j]) for e,s in terms),SCALE))<=tol[j]
                           for j in range(3)):
                        exact.add(terms)
            seen=[tuple(t) for t in mixed_matches(sig,d,caps,r,tol,HERE/"mixed_join",True)]
            assert len(seen)==len(exact) and set(seen)==exact
            matches+=len(seen)
            cases+=1
    print("Exact noncontiguous comparisons:",cases,"canonical hits:",matches)


if __name__=="__main__":regression()

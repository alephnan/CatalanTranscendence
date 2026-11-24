"""Cross-check the circular joins, modular solve and GMP rounding stream."""
import itertools
from pathlib import Path
from random import Random
import tempfile

import numpy as np

from multi_outlier import (SCALE, four_outlier_patterns, make_signatures,
                           signed_low_digits, surviving_patterns, wide_patterns)
from outlier import GUARD, HERE, PRIME, catalan_interval, center, modular_inverse


def all_patterns(d, top, caps, r):
    for degree in range(d+1,top+1):
        for lower in itertools.combinations_with_replacement(range(d+1,degree+1),r-1):
            degrees = (degree,*reversed(lower))
            if any(e>caps[i] for i,e in enumerate(degrees[1:],2)):
                continue
            for other_signs in itertools.product((-1,1),repeat=r-1):
                signs = (1,*other_signs)
                if any(e==f and s!=t for (e,s),(f,t) in zip(zip(degrees,signs),zip(degrees[1:],signs[1:]))):
                    continue
                yield tuple(zip(degrees,signs))


def check_joins():
    rng = Random(20261124)
    d,top,m = 3,12,3
    caps = {2:9,3:8,4:7}
    q = 1<<128
    unit = q//SCALE
    cases = 0
    for trial in range(20):
        raw = [[rng.randrange(q) for _ in range(m)] for _ in range(top-d)]
        for j in range(m):
            raw[7][j] = (-raw[4][j]+rng.choice((-1,0,1,unit-1))) % q
            raw[8][j] = (-raw[5][j]+raw[1][j]+rng.choice((-unit,0,unit))) % q
            raw[6][j] = (-raw[4][j]-raw[3][j]+raw[0][j]+(j+1)*unit) % q
        sig = np.array([[x//unit for x in row] for row in raw],dtype=np.int64)
        limits = [unit,2*unit,3*unit] if trial%2 else [q//7,q//9,q//11]
        for r in (2,3,4):
            tol = [(v+unit-1)//unit+r for v in limits]
            iterator = (four_outlier_patterns(sig,d,caps,tol) if r==4 else
                        surviving_patterns(sig,d,caps,r,tol,len(sig),block_size=trial%5+1))
            yielded = [tuple(terms) for terms in iterator]
            compressed,exact = set(),set()
            for terms in all_patterns(d,top,caps,r):
                residues = [sum(sign*raw[e-d-1][k] for e,sign in terms) for k in range(m)]
                rounded = [sum(sign*int(sig[e-d-1,k]) for e,sign in terms) for k in range(m)]
                if all(abs(center(value,q))<=bound for value,bound in zip(residues,limits)):
                    exact.add(terms)
                if all(abs(center(value,SCALE))<=bound for value,bound in zip(rounded,tol)):
                    compressed.add(terms)
            assert len(yielded)==len(set(yielded)) and set(yielded)==compressed
            assert exact<=compressed
            cases+=1
    return cases


def check_wide_joins():
    rng=Random(20261125)
    d,top,m=2,8,3
    caps={2:7,3:6,4:5,5:4,6:4}
    count=0
    for trial in range(12):
        sig=np.array([[rng.randrange(SCALE) for _ in range(m)] for _ in range(top-d)],dtype=np.int64)
        # Include exact ties, a wrapped interval and a four-to-six-term collision.
        if trial%3==0:
            sig[1,:]=sig[0,:]
            sig[-1,:]=(-sig[0,:]-sig[1,:]+sig[2,:]-sig[3,:]) & (SCALE-1)
        tolerances=[1,2,3] if trial%2 else [SCALE//4-1,SCALE//5,SCALE//7]
        for r in (4,5,6):
            expected=set()
            for terms in all_patterns(d,top,caps,r):
                if all(abs(center(sum(sign*int(sig[e-d-1,j]) for e,sign in terms),SCALE))
                       <= tol for j,tol in enumerate(tolerances)):
                    expected.add(terms)
            actual=[tuple(t) for t in wide_patterns(sig,d,caps,r,tolerances,HERE/"wide_join",quiet=True)]
            assert len(actual)==len(expected) and set(actual)==expected
            count+=1
    return count


def check_affine():
    rng = Random(65521)
    cases = 0
    for dim in range(2,16):
        a = np.eye(dim,dtype=np.int64)
        for _ in range(4*dim):
            i,j = rng.sample(range(dim),2)
            a[i] = (a[i]+rng.randint(-200,200)*a[j]) % PRIME
        x = np.array([rng.randint(-14,14) for _ in range(dim)],dtype=np.int64)
        rhs = (a@x)%PRIME
        recovered = (modular_inverse(a.tolist())@rhs+PRIME//2)%PRIME-PRIME//2
        assert np.array_equal(x,recovered)
        cases+=1
    return cases


def check_stream():
    b,m,d = 64,2,4
    q = 1<<b
    lo,hi = catalan_interval(b*m+GUARD,True)
    vlist = [[1,0],[-3,5],[(1<<73)-1,-(1<<69)-17]]
    rows = [([0]*d+v,0,0,0) for v in vlist]
    with tempfile.TemporaryDirectory() as directory:
        sig,tail = make_signatures(rows,d,b,m,lo,hi,0,HERE/"outlier_scan",Path(directory))
        for i,row in enumerate(sig):
            actual = signed_low_digits(d+i+1,lo,hi,b,m)
            expected = [((sum(x*y for x,y in zip(actual,v))%q)*SCALE)//q for v in vlist]
            assert expected==row.tolist()
        assert tail==d+len(sig) and all(sig[-1]==0)
        assert any(signed_low_digits(tail-1,lo,hi,b,m))
        return sig.size


if __name__ == "__main__":
    print("Exact versus compressed exhaustive joins:",check_joins())
    print("Two-coordinate bucket joins versus exhaustive enumeration:",check_wide_joins())
    print("Independently planted signed affine solves:",check_affine())
    print("GMP signatures versus Python outward binary powers:",check_stream())

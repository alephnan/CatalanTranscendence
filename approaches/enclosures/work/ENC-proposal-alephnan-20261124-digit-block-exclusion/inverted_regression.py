"""Compare signed triple slices to exhaustive canonical placements."""
from pathlib import Path
from random import Random
import re
import subprocess
import tempfile

import numpy as np

from length17_global import signed_pair_count
from multi_outlier import SCALE
from outlier import HERE,center


def run():
    rng=Random(75217)
    cases=matches=0
    d,n,rows=3,13,3
    for trial in range(27):
        sig=np.array([[rng.randrange(SCALE) for _ in range(rows)] for _ in range(n)],dtype=np.int64)
        tol=[1,3,2] if trial%2 else [SCALE//3,SCALE//6,SCALE//5]
        if trial%5==0:sig.fill(0)
        if trial%3==0:sig[-1]=(-sig[3]+sig[2]+np.array([0,1,-1]))%SCALE
        high,third=15,12
        with tempfile.TemporaryDirectory() as directory:
            file=Path(directory)/'sig';sig.astype('<u8').tofile(file)
            for first,last in ((4,high),(4,8),(9,high)):
                z=subprocess.run(list(map(str,[HERE/'inverted_three',file,d,rows,n,first,last,third,*tol])),
                                 capture_output=True,text=True,check=True)
                got=[]
                for line in z.stdout.splitlines():
                    f=line.split();assert f[0]=='HIT'
                    got.append(tuple(zip(map(int,f[1::2]),map(int,f[2::2]))))
                exact=set()
                for top in range(d+1,d+n+1):
                    for e in range(first,min(top,last)+1):
                        for h in range(d+1,min(e,third)+1):
                            for s in [-1,1]:
                                for t in [-1,1]:
                                    if (top==e and s<0) or (e==h and s!=t):continue
                                    terms=((top,1),(e,s),(h,t))
                                    if all(abs(center(sum(k*int(sig[x-d-1,i]) for x,k in terms),SCALE))
                                           <=limit for i,limit in enumerate(tol)):exact.add(terms)
                assert set(got)==exact and len(got)==len(exact)
                assert int(re.search(r'signed pairs (\d+)',z.stderr)[1])==signed_pair_count(first,last,third,d)
                cases+=1;matches+=len(got)
    print('Inverted triple exact comparisons:',cases,'canonical hits:',matches)


if __name__=='__main__':run()

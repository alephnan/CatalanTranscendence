"""Certify the optimal parity-restricted denominator and homogeneous minimum."""

from fractions import Fraction as F

from interpolate import floor_sum, least_odd_pair
from replay import explicit_jets


def convergents(x):
    n,d=x.numerator,x.denominator
    p0,p1,q0,q1=0,1,1,0
    while d:
        a,remainder=divmod(n,d)
        p0,p1=p1,a*p1+p0
        q0,q1=q1,a*q1+q0
        yield p1,q1
        n,d=d,remainder


def strictly_shorter(qmax, slope, margin):
    # Number of integer pairs with 1<=q<=qmax and |a-slope*q|<margin.
    b,d=slope.numerator,slope.denominator
    s,t=margin.numerator,margin.denominator
    hi=floor_sum(qmax,d*t,b*t,b*t+s*d-1)
    lo=floor_sum(qmax,d*t,b*t,b*t-s*d)
    return hi-lo


def shortest(qsquare,slope):
    def size(a,q):
        return max(abs(q),qsquare*abs(a-slope*q))
    candidates=[(1,0),*convergents(slope)]
    best=min(candidates,key=lambda point:size(*point))
    height=size(*best)
    # The open strip check proves minimality independently of this candidate list.
    assert height<=qsquare and strictly_shorter(height.__ceil__()-1,slope,height/qsquare)==0
    return height,best


def run():
    raw,_,product=explicit_jets(97)
    aa,cc=raw[0],product[0]
    below=above=0
    max_ratio=(F(0),None)
    smallest=(F(1000),None)
    for n in range(1,97):
        aa+=raw[n]
        cc+=product[n]
        if n<8 or n%4:
            continue
        lo,hi=cc/aa,(cc+product[n+1])/(aa+raw[n+1])
        width=hi-lo
        assert width>0
        center=(lo+hi)/2
        for k in sorted({1,max(1,n//3),n//2,(3*n)//4,n}):
            power=2**k
            qsquare=power/width
            a,q=least_odd_pair((1-hi)/power,(1-lo)/power)
            size,pair=shortest(qsquare,(1-center)/power)
            assert size<=q and q*size<=10*qsquare
            ratio=q*q/qsquare
            below+=int(ratio<1)
            above+=int(ratio>=1)
            if ratio>max_ratio[0]:
                max_ratio=(ratio,(n,k,q,pair))
            if ratio<smallest[0]:
                smallest=(ratio,(n,k,q,pair))
    print(f'{below+above} globally optimal odd denominators and exact homogeneous minima; '
          f'{below} below the critical scale, {above} at or above it.')
    for label,(value,(n,k,q,pair)) in [('smallest',smallest),('largest',max_ratio)]:
        lower=(value*1000).__floor__()
        print(f'{label} squared ratio: n={n}, k={k}, q={q}, '
              f'homogeneous (a,q)={pair}, 1000 q^2/Q^2 in [{lower},{lower+1}].')


if __name__=='__main__':
    run()

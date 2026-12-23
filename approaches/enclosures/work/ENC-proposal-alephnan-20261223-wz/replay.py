"""Exact prime-band, valuation and quadratic controls. Python 3.10+ standard library.
Run python -B replay.py. Only the three displayed log rates use floating point.
"""
import math
from math import comb, factorial, isqrt, prod
from fractions import Fraction as Q


def endpoints(stop):
    R,c,F = [Q(0)],[Q(1,450)],[Q(1)]
    for j in range(stop):
        R.append(R[-1]+(580*j*j+976*j+411)*c[-1])
        c.append(c[-1]*Q(32*(j+1)**3*(2*j+1),9*(6*j+7)**2*(6*j+11)**2))
        F.append(c[-1]*18*(6*j+11)**2)
    return R,c,F

def F(j):
    return Q(16**j * factorial(j)**2 * factorial(2*j),
             prod(range(2*j+1,6*j+2,2))**2)


def modq(t, q):
    return t.numerator * pow(t.denominator, -1, q) % q


def prime(p):
    return p >= 2 and all(p % j for j in range(2,isqrt(p)+1))


def strip(j, p):
    m = (p-1)//2
    assert j <= m
    H = [0]
    for h in range(1,2*j+1):
        H.append((H[-1]+pow(h,-1,p)) % p)
    total = sum((-1)**h * comb(2*j,h)**2 * (1+p*(H[h]-H[2*j-h]))
                for h in range(min(2*j,m-j)+1))
    return (-1)**m * (1-(-1)**j*pow(comb(2*j,j),-1,p*p)*total) % (p*p)


def check_primes(R, c):
    a = b = 0
    for p in [x for x in range(5,200) if prime(x)] + [1601,1607]:
        assert prime(p)
        m = (p-1)//2
        for j in range(0 if p < 200 else 800,m+1):
            assert modq(p*p*R[j],p*p) == strip(j,p)
            a += 1
        for j in range(m+1,5*p//6+1):
            assert modq(18*p*p*R[j],p) == (-1)**m*17 % p
            b += 1
    assert (a,b) == (2138,2478)
    print("Prime identities:",a,"binomial mod p^2,",b,"plateau mod p.")
    # Certify the actual first correction digits by an interval for alpha - G.
    scale = 1 << 512
    u = isqrt(2*scale**2)
    lo = c[799]*u/(4*scale) - F(1600)
    hi = c[799]*(u+1)/(4*scale)
    corr = [Q(0)]
    for j in range(800,816):
        e = (lo/(2*c[j])+Q(1,2))//1
        assert abs(e) <= 91
        lo -= 2*e*c[j]
        hi -= 2*e*c[j]
        assert -c[j] < lo < hi < c[j]
        corr.append(corr[-1]+2*e*c[j])
    assert corr[3] == 64*c[800]+116*c[801]+74*c[802]
    for j,p,expect in [(801,1601,(1513,1336)),(803,1607,(0,237))]:
        x,y = R[j],R[j]+corr[j-800]
        pair = (modq(p*p*x,p),modq(p*p*y,p))
        assert pair == expect
        if p == 1607:
            assert x.denominator % p == 0 and x.denominator % (p*p) != 0
            assert y.denominator % (p*p) == 0 and y.denominator % (p**3) != 0
        print("j =",j,"p =",p,"original and changed p^2 R_j mod p:",pair)


def primes(limit):
    return [p for p in range(5,limit+1) if all(p%i for i in range(2,math.isqrt(p)+1))]

def check_bands(R,c,F):
    def residue(x,p):
        return x.numerator*pow(x.denominator,-1,p)%p
    stats=[0]*5
    for p in primes(191):
        l,m,h=p//6,p//2,5*p//6
        s=(-1)**m
        for a in range(0,(p+5)//6+1):
            if 6*a-1>=p or a*p>=len(R):break
            base=a*p
            assert residue(p**2*R[base]-s*R[a],p**2)==0
            stats[0]+=1
            for j in range(p):
                k=base+j
                if k>=len(R) or 6*k+5>=p*p:break
                exponent=2*(j>=l)-(j>m)+2*(j>=h)
                assert residue(c[k]*p**exponent,p)!=0
                e=2+(j>h)
                assert R[k].denominator % p**(e+1) != 0
                stats[1]+=1
                if j<=l:
                    assert residue(p*p*R[k]-s*R[a],p)==0
                    stats[2]+=1
                if l<=j<=m and 6*a+5<p:
                    assert residue(c[k]/(F[a]*c[j]),p)==1
                    stats[3]+=1
                if m<j<=h and 6*a+5<p:
                    assert residue(p*p*R[k]-s*(R[a]+Q(17,18)*F[a]),p)==0
                    stats[4]+=1
    print('Checks of block, exponent, first band, unit ratio, second plateau:',*stats)

def countermodel():
    # Use units c_(J-1) and exact rational brackets, avoiding any numerical G.
    J=2400;scale=1<<512;u=math.isqrt(2*scale**2)
    # F_(2J)/c_(J-1) <= 18(6J-1)^2 160^(-J-1) since F_(i+1)<F_i/160.
    assert 18*(6*J-1)**2*scale<160**(J+1)
    lo,hi=Q(u,4*scale)-Q(1,scale),Q(u+1,4*scale)
    assert 0<lo<hi<1
    def ratio(j):
        return Q(32*(j+1)**3*(2*j+1),9*(6*j+7)**2*(6*j+11)**2)
    def scaled(j):
        Z=(6*j+1)**2*(6*j+5)**2
        power=1
        while power<Z:power*=3
        return Q(Z,power)
    c=ratio(J-1)
    assert 18*(6*J+5)**2*c>162
    changes=[]
    for i in range(J+1,J+9):
        c*=ratio(i-1);g=c*scaled(i)
        assert c/3<g<=c
        m=math.floor(lo/(2*g)+Q(1,2))
        assert -g<lo-2*m*g<hi-2*m*g<g
        changes.append(m)
    j=J+1
    pset=[x for x in primes(4*j) if x>3*j]
    assert len(pset)>=5 and any(changes[0]%x for x in pset)
    print('First three countermodel corrections m_j:',*changes[:3])
    # Check the extra squared factors protect each entering prime in both bands.
    for p in primes(97):
        for j in [p//6,5*p//6]:
            assert scaled(j).numerator%(p*p)==0

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run with assertions enabled.')
    # The positive summand is 1/((6a+5)(a+1)) and its tail lies between
    # 1/(6(L+1)) and 1/(6(L-1)) by integral comparison.
    stop=1024; scale=10**14
    partial=sum(scale//((6*a+5)*(a+1)) for a in range(stop))
    lower=12+Q(partial,scale)+Q(1,6*(stop+1))
    upper=12+Q(partial+stop,scale)+Q(1,6*(stop-1))
    assert Q(1231351,100000)<lower<upper<Q(1231352,100000)
    print("Certified 12.31351 < C* < 12.31352")
    R,c,diagonal=endpoints(2312)
    for n in [8,17,34]:
        N=2*n*n
        q=n+1
        ratio=diagonal[n]*q**4/(diagonal[N]*(N+1)**4)
        T=1<<((ratio.numerator//ratio.denominator).bit_length()-1)
        B=T//q**2
        M=math.ceil(2/(q*diagonal[n]))
        A,D=R[N].numerator,R[N].denominator
        H=(D-A)//M
        assert H>B and D>2*B
        print("n, N, log(D)/N, log(B)/N, log(H/B)/N:", n, N,
              round(math.log(D)/N,6), round(math.log(B)/N,6),
              round((math.log(H)-math.log(B))/N,6))
    check_primes(R,c)
    check_bands(R,c,diagonal)
    countermodel()
    print("All finite controls passed. No asymptotic conclusion inferred.")

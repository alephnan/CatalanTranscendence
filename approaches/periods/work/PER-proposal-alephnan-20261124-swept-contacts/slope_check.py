"""Exact finite controls for many-slopes.md and two-centers.md."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))


def residue_sign(a,p):
    symbol=pow(a%p,(p-1)//2,p)
    require(symbol in (1,p-1),"nonunit Legendre input")
    return 1 if symbol==1 else -1


def mul(a,b,p,size):
    return [sum(a[j]*b[n-j] for j in range(max(0,n-len(b)+1),min(n+1,len(a))))%p
            for n in range(size)]


def inverse_one(a,p):
    require(a[0]%p==1,"constant term")
    h=[1]
    for n in range(1,len(a)):
        h.append(-sum(a[n-i]*h[i] for i in range(n))%p)
    return h


def a_series(p):
    y=[0 if n%2==0 else 2*(-1)**((n-1)//2) for n in range(p+1)]
    square=mul(y,y,p,p+1)
    return [-(l+r)*pow(64,-1,p)%p for l,r in zip(y,square)]


def check_arctangent_classes():
    qs=(5,13)
    scale=4
    seen={}
    for p in range(7,500):
        if not prime(p) or p in qs:
            continue
        chi=residue_sign(-1,p)
        signs=tuple(residue_sign(-q,p) for q in qs)
        key=(chi,signs)
        if key in seen:
            continue
        seen[key]=p
        a=a_series(p)
        differential=[(n+1)*a[n+1]%p for n in range(p)]
        square=mul(a,a,p,p)
        expression=[0]*p
        for i,q in enumerate(qs):
            denom=[q*pow(scale*scale,-1,p)*x%p for x in square]
            denom[0]+=1
            term=inverse_one(denom,p)
            expression=[(l+(1<<i)*r)%p for l,r in zip(expression,term)]
        actual=mul(differential,expression,p,p)[p-1]
        expected=-pow(32,-1,p)*sum((1<<i)*sg for i,sg in enumerate(signs))%p
        require(actual==expected,"Cartier coefficient for the arctangent sum")
        if len(seen)==8:
            break
    require(len(seen)==8,"missing joint character class")
    print("All 8 joint classes for q=5,13 passed a direct derivative-coefficient check.")


def label(m):
    n=m//4+1
    return (n&-n).bit_length()-1


def check_fixed_germ():
    for r in range(8):
        modulus=1<<(r+3)
        for odd_residue in (1,3):
            classes=[j for j in range(odd_residue,modulus,4) if label(j)==r]
            require(len(classes)==1,"wrong fixed-germ class count")
    for p in (7,11,17,23,31,41,61):
        a=a_series(p)
        differential=[(n+1)*a[n+1]%p for n in range(p)]
        denominator=[2*x%p for x in a[:p]]
        denominator[0]+=1
        expression=[2*x%p for x in inverse_one(denominator,p)]
        power=[1]+[0]*(p-1)
        for m in range(1,p+1):
            expression=[(left+label(m)*right)%p for left,right in zip(expression,power)]
            power=mul(power,a,p,p)
        actual=mul(expression,differential,p,p)[p-1]
        require(actual==-(2+label(p))*pow(32,-1,p)%p,"fixed-germ return")
    print("The first 8 fixed-germ levels have the stated two residue classes; 7 prime coefficients agree.")


def check_transverse():
    slopes=[F(j,32) for j in (-3,-1,1,3)]
    for chi,other,c,cp,Y,w in product((-1,1),(-1,1),slopes,slopes,(-2,1),(1,3)):
        X=7+2*Y*w+chi*w*w
        Z=Y+chi*w
        K=c*w
        def normal(t):
            x=X+2*Z*t+other*t*t
            z=Z+other*t
            k=K+cp*t
            return x-7-2*z*k/c+chi*k*k/(c*c)
        require(normal(0)==0 and (normal(1)-normal(-1))/2==2*(1-cp/c)*Y+2*(chi-other)*w,
                "transverse linear coefficient")
        require((c==cp and chi==other)==(2*(1-cp/c)==0 and 2*(chi-other)==0),
                "incorrect identical class")
    print("Every class other than the initial class is transverse.")


def log_near(x):
    """Bounds for 1<=x<=2 by a positive series with geometric tail."""
    require(1<=x<=2,"log argument")
    z=(x-1)/(x+1)
    terms=14
    low=sum(2*z**(2*k+1)/(2*k+1) for k in range(terms))
    high=low+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return low,high


def logs(n):
    exponent=n.bit_length()-1
    lo2,hi2=log_near(F(2))
    lo,hi=log_near(F(n,1<<exponent))
    return lo+exponent*lo2,hi+exponent*hi2


def harmonic(n):
    return logs(n+1)[0],1+logs(n)[1]


def stats(s,Q):
    h0,h1=harmonic(s)
    lq,uq=logs(Q)
    l2,u2=logs(2)
    l3,u3=logs(3)
    N=comb(s+3,3)
    return (N,32*(lq+4*h0)+8*l2,32*(uq+4*h1)+8*u2,2*h0+l3+lq,2*h1+u3+uq)


def rate(d,s,R,subsequence):
    n=5
    qs=[]
    while len(qs)<R:
        if n%4==1 and prime(n):
            qs.append(n)
        n+=4
    M=1
    while M*M<qs[-1]:
        M*=2
    Q=64*M
    N,bl,bu,vl,vu=stats(s,Q)
    D=d*s
    if subsequence:
        ul=uu=d*(1+4*D)
    else:
        ld,ud=logs(D+1)
        ul=d*(1+2**41*(D+1)*(1+ld))
        uu=d*(1+2**41*(D+1)*(1+ud))
    tlo=1/(4*(uu*vu+logs(20)[1]))
    thi=1/(4*(ul*vl+logs(20)[0]))
    hhi=2*bu/(N-8)
    require(uu*hhi<F(1,4),"swept rate hypothesis")
    require(tlo/(2*s*2**(R+1))>hhi,"distinct factor threshold")
    s1=s//8
    s0=s-s1
    n0,_,b0u,_,_=stats(s0,Q)
    n1,_,_,_,v1u=stats(s1,Q)
    # Drop the negative term -8*tau*log(2) for an upper bound on b0.
    b0=b0u/((1-thi)*n0-8)
    b1=2*d*(s1+1)*v1u*thi/(n1-2*d*(s1+1))
    require(b0+b1<F(8,5)*bl/(N-8),"two-center counting ratio")
    print(f"d={d}, s=2^{s.bit_length()-1}, R={R}, Q={Q}: {2**(R+1)} distinct factors; two-center cost < 8/5 of the origin box threshold.")


if __name__=="__main__":
    check_arctangent_classes()
    check_fixed_germ()
    check_transverse()
    rate(2,2**96,18,False)
    rate(2,2**96,60,True)

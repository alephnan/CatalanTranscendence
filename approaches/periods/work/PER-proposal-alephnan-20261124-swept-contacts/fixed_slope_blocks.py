"""Independent integer and rational controls for the fixed binary-block auxiliary."""
from fractions import Fraction
from math import comb, factorial


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def power_divmod(value, bits):
    # Reading more bits than an ordinary integer has leaves only zero higher bits.
    if bits >= value.bit_length():
        return 0,value
    return divmod(value,1<<bits)


def pair(a,b):
    return (a+b)**2+a


def read(m):
    n=m//4
    v=((n+1)&-(n+1)).bit_length()-1
    b=((n+1)//(1<<v)-1)//2
    b1,u=power_divmod(b,v)
    ell=(1<<v)-1+u
    b2,t=power_divmod(b1,ell)
    level=(1<<ell)-1+t
    _,j=power_divmod(b2,level)
    return level,j,1+pair(pair(ell,t),j)


def coordinates(level):
    ell=(level+1).bit_length()-1
    v=(ell+1).bit_length()-1
    return ell,v


def threshold(level):
    ell,v=coordinates(level)
    return 1<<(level+ell+2*v+2)


def base_for_n(level,j):
    ell,v=coordinates(level)
    t=level+1-(1<<ell)
    u=ell+1-(1<<v)
    return (1<<v)-1+(u<<(v+1))+(t<<(2*v+1))+(j<<(2*v+1+ell))


def finite_classes():
    labels=set()
    for level in range(9):
        ell,v=coordinates(level)
        period=1<<(level+ell+2*v+1)
        expected={base_for_n(level,j):j for j in range(1<<level)}
        check(len(expected)==1<<level, "repeated finite residue")
        for odd in (1,3):
            seen={}
            for n in range(period):
                candidate,j,label=read(4*n+odd)
                if candidate==level:
                    seen[n]=j
                    check(label==1+pair(pair(ell,level+1-(1<<ell)),j), "decoded wrong label")
            check(seen==expected,"class disagrees with its arithmetic progression")
        for j in range(1<<level):
            label=read(4*base_for_n(level,j)+1)[2]
            check(label not in labels,"different pairs have the same slope")
            labels.add(label)
    print("All joint residues through level 8 agree with direct decoding; 511 labels are distinct.")


def growth_and_counts():
    for m in list(range(1,20001))+[4*((1<<j)-1)+1 for j in range(1,16)]:
        n=m//4
        check(read(m)[2]<=156*(n+1)**4,"polynomial label bound")
    for k in range(100):
        c=threshold(k)
        check(1<threshold(k+1)//c<=16,"threshold spacing")
        for L,winner in [(c,k-1),(c+1,k)]:
            n=sum(2*(1<<j) for j in range(k+2) if threshold(j)<L)
            check(n==2*((1<<(winner+1))-1),"strict-boundary census")
    subtotal=Fraction(0)
    for v in range(3):
        mass=Fraction(0)
        first_ell=(1<<v)-1
        last_ell=(1<<(v+1))-2
        for ell in range(first_ell,last_ell+1):
            for level in range((1<<ell)-1,(1<<(ell+1))-1):
                mass+=Fraction(2*(1<<level),threshold(level))
        check(mass==Fraction(1,1<<(v+1)),"wrong density mass")
        subtotal+=mass
    check(subtotal==Fraction(7,8),"wrong cumulative density")
    print("Polynomial growth controls, threshold endpoints and grouped density masses passed.")


def coefficient_control():
    q=Fraction
    for p in (7,11,13,17,19,23):
        y=[q(0) if i%2==0 else q(2*(-1)**((i-1)//2)) for i in range(p+1)]
        a=[-(y[i]+sum(y[j]*y[i-j] for j in range(i+1)))/64 for i in range(p+1)]
        power=[q(1)]+[q(0)]*p
        total=q(0)
        for m in range(1,p+1):
            power=[sum(power[j]*a[i-j] for j in range(i+1)) for i in range(p+1)]
            total+=(read(m)[2]+(-1)**(m+1)*2**m)*power[p]/m
        cleared=p*total
        actual=cleared.numerator*pow(cleared.denominator,-1,p)%p
        check(actual==(-(2+read(p)[2])*pow(32,-1,p))%p,"ordinary prime coefficient")
    print("Six exact rational Taylor coefficients have the predicted prime returns.")


def finite_rate():
    q=Fraction
    for arg,bound in ((2,q(7,10)),(3,q(11,10)),(20,q(3))):
        check(sum(bound**j/factorial(j) for j in range(20))>arg,"log upper bound")
    d,s=2,2**96
    H_upper=1+96*q(7,10)
    V_upper=2*H_upper+6*q(7,10)+q(11,10)
    B_upper=32*(6*q(7,10)+4*H_upper)+8*q(7,10)
    h_upper=2*B_upper/(comb(s+3,3)-8)
    D=d*s
    # D+1<2^98 gives an outward bound on the logarithm in E_D.
    for name,U_upper in (("all-index",d*(1+2**41*(D+1)*(1+98*q(7,10)))),
                         ("subsequence",d*(1+4*D))):
        check(U_upper*h_upper<q(1,4),"height hypothesis")
        L_lower=1/(8*s*h_upper*(U_upper*V_upper+3))
        k=0
        while threshold(k+1)<L_lower:
            k+=1
        check(threshold(k)<L_lower,"no qualifying class")
        print(f"At d=2, s=2^96, the {name} bound includes levels through {k}: "
              f"{2*((1<<(k+1))-1)} distinct factors on this one fixed germ.")


if __name__=="__main__":
    finite_classes()
    growth_and_counts()
    coefficient_control()
    finite_rate()

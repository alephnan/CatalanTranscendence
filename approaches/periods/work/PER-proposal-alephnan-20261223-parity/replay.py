"""Finite evidence for Catalan parity pairs at the prescribed WZ cutoff.
Python 3.10+, standard library only. No discovery code or numerical tolerances needed.
Run as python -B replay.py, with assertions enabled.
"""
import math
from fractions import Fraction as Q

# A scalar suffices. The entire integer chain and both digit points are reconstructed.
SCALARS = {
    8: int(
        "136bb5a171b5e01d805c70680e1d634cc7f77e75c6b861c9af89aab7e2fbcc624ddd1afb0378"
        "6328c5ce2894ce13fe229203b4dcfd53f65811d0fb2925be5e6ce062a1e3ae7b2fb993e14", 16),
    17: int(
        "46bdebe223c5bc229c55bab2cd6ad81e5f02c4d6b91ff200156ce3e0967976c1d33670e6fd27"
        "28fe560b79b7c6229010a956308a53bdd21eb3617eecc87fd3ca366f391faa4a48fd5ddbfbfd"
        "4a4299e0ebec7f3f64388768e70c788044f7572058d7338ab90a8c53b72e8448dd2e67c0a719"
        "85d0a454afaa8f6361a3bb7a6790cc78b57646ed6a7021558adce528d14a1a3813573127ce47"
        "6bfe7a5629f7ce964b3b87b33c920faa5284d20ff95863d77eafc73c2dd7bc5422bcb4144162"
        "563c71adc3eabc78862fc97431cec87426100cd51b31a3767add3d9c6f5f2d4299304f9f0027"
        "28b329f2b60bddae944a1582ec358e8a4074f9f3f5fb63eadc9e03bdde1f3cba46dac254330a"
        "56ce80d5701be765d1360470243d6fa3be08b02c77f978b5fbdd89f3e83b99b9f5613c8", 16),
    34: int(
        "a9e3c7993d20c98c86f97ffc41597dac415e26a4312c40af518333f2d404e42354f9d4c53d66"
        "4fbc1150e33beee0910e39dee92a81596d9208e02491120d5c4346d4d527424421663f76f728"
        "9e90b1a48298afdb81f08fc5698e32463aaee4e8a78d07ddd422d20e23523779ede8b99b24f3"
        "fc3e400f4ee862345c5d109b699cfeaeefeaf0e55408bcd48e3907f4ebf4181ee885f0265c3c"
        "86fbc12f145275143d764d2933d5712b0ae67ba1375f9b7d811f92495c96b9f34260ed636d59"
        "9e6c7d7ac7436b13051f5385ccc25a0098074a52f5d4ad1a0c37b65e8d1a341b30dfd437c176"
        "ebbb17637659155b67584dcb9b831daf4e90159de5cd8d80fa2c9e35ba64504930d93639a351"
        "5a298b8c87384388afe5b296ba4871fb2568ceee31a1d9546c39e5e35f923c3fa82b25c031d6"
        "f3bb8a44b1e678ce2b6ac614b60678db19e645e3528886c28df79a3d5d6a14ecd4a28d9b2e4a"
        "6437af4ba7bab3d9697b9cc0440836203af3069d1cdaa12d39ba8fcbed8b934ee51cc52a8c2d"
        "868bd4f51f738daa4954da75556171a7db4ffd9b0b843ba683fed4761fa84bf50aaf13279252"
        "fe12c1889f727f8658b7c2c31123788e075bebab3d18734ba228bffed69f145d71db5c394495"
        "e756d273387ba83f81225d84d0ba8a569eee72362f4f5dcd24edf30bf639a9acae1583d6e7a3"
        "23ea01bd36fc8fc9bda3ca30f9e2e1209bf3c70dbf742adc11271b6bee5bfd966dcb1771f421"
        "627ebe2dcd50ae2ab91eeabf808388fcb9dad3a78ed1ef8b35f885e6186b7ce7953046f8dcd8"
        "16e300973b293669aa6374985fb160608b472ee693d629b2f7f8d081f25eb212bede7224094b"
        "42b873b73226c379d8dc1d4a0e4af4422e0d5b1ce84001bdbf1db77e094973f855dc1ed564e8"
        "9428b58ccdafd571e3454f738ec6ca28c957331c311039d43ac9499f17003771f5ce8ce11510"
        "ceb0321154112310c4591cbae75813fce4abc743c09570c6ffe475458bd30fd8c604ca70ae8a"
        "82cd1d00286bc6bf0dc2a2b65436ea726836f920d412b9d424906fdc8f7ff5b93774fc4575ff"
        "db2bd98c517168637c611f444d21b002a824603eadc28059cda1c18e43be530ef7b82ef007b5"
        "e765ad773ceccdd9fcaa4f1fa2c078ff06f87ddb43218e752aa038651ddc64fd7c25ff0cfc9c"
        "2b7ec01d6d76a7be87e3b164428988bc49871d8b0053e1320065612925cd87d43da79dd293ed"
        "27afee1f7779a323cd945bec71e647eb1850f77decdccf7b2ea92ec50e73b93140db0fe412f4"
        "a83a7a0e353ee434582532a6b1bf338488b5aa10b6903329745ad806b31b1ebf322b6b86f6f7"
        "f7a9446010b5a35caed10dfced26d1573427cc72c1d2a3bb991abf2609961f7c624a777aa6fb"
        "bb15ba24ab676d76debbf484b18e6caf52ccf14a2c46a8db22354fb63200c093b66f70b7e323"
        "70124a8cc10df60861d0833e656cde91fa70af00b120f3ed69e7669e808b6d53a414d4af06d0"
        "035b2feca6283efd3e7a9a4644c8b8dc2ead28e04db7829ea35e7c72ff59d8d856bb60536149"
        "7c4d503ea045a7c92d3d3e9ed60809a549d8b6d569caec7db613b255a37d6020220207a5a901"
        "05f55e", 16),
}

def endpoints(stop):
    R,c,F = [Q(0)],[Q(1,450)],[Q(1)]
    for j in range(stop):
        R.append(R[-1]+(580*j*j+976*j+411)*c[-1])
        c.append(c[-1]*Q(32*(j+1)**3*(2*j+1),9*(6*j+7)**2*(6*j+11)**2))
        F.append(c[-1]*18*(6*j+11)**2)
    return R,c,F

def binary_rank(rows):
    pivots={}
    for v in rows:
        while v:
            j=v.bit_length()-1
            if j not in pivots:
                pivots[j]=v
                break
            v^=pivots[j]
    return len(pivots)

def labels(n):
    Qk=1
    for k in range(1,n+1):
        if 2**(k+1)-2+k>n:break
        Qk=(Qk<<(1<<k))^(Qk<<1)
        yield Qk

def cyclic_key(u,A,D):
    # Recover the key one digit at a time with exact integer divisions.
    # Solve D z_(i+1) = A z_i + u_i for z_0 successively modulo D^(i+1).
    inv=pow(A,-1,D)
    start=0
    f=g=current_power=1
    w=0
    for x in u:
        r=(-(A*w+x)*(g*inv%D))%D
        start+=r*f
        # If z0 grows by r D^i, z_i grows by r A^i
        w,rem=divmod(A*(w+r*current_power)+x,D)
        assert rem==0
        f*=D
        g=g*inv%D
        current_power*=A
    return start

def check_pair(n,b,R,F):
    N,q=2*n*n,n+1
    Y=R[N];A=Y.numerator;D=Y.denominator
    for t in [n,N]:
        # Independent product check for the WZ diagonal step.
        assert F[t]==Q(16**t*math.factorial(t)**2*math.factorial(2*t),
                       math.prod(range(2*t+1,6*t+2,2))**2)
    ratio=F[n]*q**4/(F[N]*(N+1)**4)
    T=1<<((ratio.numerator//ratio.denominator).bit_length()-1)
    B=T//(q*q);M=math.ceil(2/(q*F[n]))
    H=(D-A)//M
    assert T<=ratio<2*T and 0<B//M**n<=b<=B
    assert D%4==2 and A%2 and D>2*B
    z=[b]
    for i in range(n):
        z.append((2*A*z[-1]+D)//(2*D))
    u=[D*y-A*x for x,y in zip(z,z[1:])]
    assert max(map(abs,u))<=H
    pos=[max(x,0) for x in u];neg=[max(-x,0) for x in u]
    assert all(0<=x<=H for x in pos+neg)
    # Check (11) by constructing each key separately, then taking the cyclic difference.
    assert (cyclic_key(pos,A,D)-cyclic_key(neg,A,D))%D**n==b
    parity=lambda seq:sum((y&1)<<i for i,y in enumerate(seq))
    def labelmask(seq):
        e=parity(seq)
        return [((e&mask).bit_count()&1) for mask in labels(n)]
    assert all(x!=y for x,y in zip(labelmask(pos),labelmask(neg)))
    assert all(labelmask(u)) and labelmask(u)==labelmask(z)
    d=n//2
    rows=[(parity(z)>>j)&((1<<(d+1))-1) for j in range(d+1)]
    assert binary_rank(rows)==d+1
    assert z[d]%2 and all(x%2==0 for x in z[d+1:])
    # Endpoint interpolation in real G with exact local errors for both tails.
    for value in [Y+8*F[N]/9,Y+F[N]]:
        v=value.numerator;w=value.denominator
        assert all(M*abs(w*y-v*x)<w-v for x,y in zip(z,z[1:]))
    slack_b=(B//b).bit_length()-1
    slack_u=(H//max(map(abs,u))).bit_length()-1
    print('n',n,'N',N,'b bits',b.bit_length(),'D bits',D.bit_length(),
          'k',len(labelmask(z)),'Hankel order',d+1,'odd indices',
          [i for i,v in enumerate(z) if v&1],'slack bits',slack_b,slack_u)
    print('  finite log(D)/N, log(B)/N, log(B/M^n) for display:',
          round(math.log(D)/N,6),round(math.log(B)/N,6),round(math.log(B)-n*math.log(M),3))

# Independent check on the original WZ pair, taking the left edge then the top edge.
def path(n):
    f=Q(1);s=Q(0)
    for j in range(n):
        s+=f*Q(40*j*j+56*j+19,2*(4*j+3)**2)
        f*=-Q(32*(j+1)**3*(2*j+1),(4*j+3)**2*(4*j+5)**2)
    for k in range(n):
        s+=f
        f*=-Q((2*k+1)**2,(2*k+4*n+3)**2)
    return s,f


def independent_check(n,b):
    N=2*n*n
    Y,_=path(N); f=path(n)[1]
    A,D=Y.numerator,Y.denominator
    M=-(-2//((n+1)*f))
    # Direct power rounding using exact dyadic bounds for Y. Both ends agree.
    P=1<<(b.bit_length()+M.bit_length()+50)
    s=P*A//D
    low=high=P*b
    sign=[]
    for i in range(n+1):
        v=(2*low+P)//(2*P)
        assert M*max(abs(low-v*P),abs(high-v*P)) < P//100
        sign.append(v&1)
        low=low*s//P
        high=-(-high*(s+1)//P)
    from itertools import product
    for k in range(1,10):
        if 2**(k+1)-2+k>n:break
        assert sum(sign[sum(ls)] for ls in product(*[(1,1<<j) for j in range(1,k+1)]))%2
    assert sign[n//2]==1 and not any(sign[n//2+1:])
    print('Independent WZ boundary path and expanded parity sums',n, [i for i,x in enumerate(sign) if x], flush=True)


def binary_control():
    # Q_k as a bit polynomial. Check every nonzero binary polynomial of degree <=k.
    q = 1
    for k in range(1,11):
        q = (q << (1<<k)) ^ (q << 1)
        assert q.bit_length()-1 == 2**(k+1)-2
        for f in range(1,2**(k+1)):
            v = q
            while v.bit_length() >= f.bit_length():
                v ^= f << (v.bit_length()-f.bit_length())
            assert v == 0
    print("Binary polynomial divisibility through k=10 passed.")


if __name__=='__main__':
    if not __debug__:raise SystemExit('Run with assertions enabled.')
    assert 96**2*Q(22,7)<176**2 and 176<Q(729,4)
    assert 49**4<Q(729,4)**3
    assert (2*Q(33,10)*49*24)**2*Q(4,3)<Q(27,10)**20
    R,c,F=endpoints(2*max(SCALARS)**2)
    for n,b in SCALARS.items():check_pair(n,b,R,F)
    for n,b in SCALARS.items():independent_check(n,b)
    binary_control()
    print('All finite tests passed. No infinitude claim follows from this run.')

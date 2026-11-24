"""Second author checks: other coordinate, separate Catalan interval and local pole tests."""
from fractions import Fraction as Q
from math import comb, gcd
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run without -O: certificates use assertion checks.")

HERE = Path(__file__).resolve().parent


def direct_enclosure(m=416):
    # Integrate the first m terms of (1/2) sum ((1-t^2)/2)^k directly.
    # The integral of the positive remainder is < 2^-m.
    co = [0]*m
    for k in range(m):
        h = 1 << (m-1-k)
        b = 1
        for j in range(k+1):
            co[j] += b*h if j % 2 == 0 else -b*h
            b = b*(k-j)//(j+1)
    low = sum(Q(co[j], (2*j+1)**2) for j in range(m)) / 2**m
    return low, low + Q(1, 2**m)


def check_intervals(row, endpoints):
    a, b, c = row["ascending"]
    assert c > 0 and gcd(a, b, c) == 1
    low, high = endpoints
    vertices = [low, high]
    vertex = Q(-b, 2*c)
    if low < vertex < high:
        vertices.append(vertex)
    values = [a+x*(b+c*x) for x in vertices]
    for val in values:
        assert row["value_sign"]*val > 0
        targets = (
            ("value_abs_floor_log2", abs(val)),
            ("monic_value_abs_floor_log2", abs(val)/c),
            ("rough_score_floor_log2", row["rough_leading"]**2*abs(val)/c),
            ("score_floor_log2", row["l1"]*abs(val)),
        )
        for key, x in targets:
            lo = Q(2)**row[key]
            assert lo <= x < 2*lo


def modular_projective(n, p):
    """Solve the full, homogeneous system in w with evaluation at w=1/2."""
    F = [1]
    for i in range(1, 3*n+2):
        F.append(sum((-1)**j * comb(i-1, j-1) * pow((2*j+1)**2, -1, p)
                     for j in range(1, i+1)) % p)
    sq = [sum(F[j]*F[r-j] for j in range(r+1)) % p for r in range(len(F))]
    unit = [1]+[0]*(len(F)-1)
    N = 3*n+3
    M = [[f[r-j] if r >= j else 0 for f in (unit, F, sq) for j in range(n+1)]
         for r in range(N-1)]
    pivots = []
    for col in range(N):
        r = len(pivots)
        top = next((k for k in range(r, N-1) if M[k][col]), None)
        if top is None:
            continue
        M[top], M[r] = M[r], M[top]
        inv = pow(M[r][col], -1, p)
        M[r] = [x*inv % p for x in M[r]]
        for k in range(N-1):
            if k != r and M[k][col]:
                v = M[k][col]
                M[k] = [(a-v*b)%p for a,b in zip(M[k], M[r])]
        pivots.append(col)
    assert len(pivots) == N-1
    free, = set(range(N)) - set(pivots)
    x = [0]*N
    x[free] = 1
    for i,j in enumerate(pivots):
        x[j] = -M[i][free] % p
    w = pow(2,-1,p)
    return [sum(x[k*(n+1)+j]*pow(w,j,p) for j in range(n+1)) %p for k in range(3)]


def mod_inputs(n, mod):
    """Independent coefficients: use partial fractions for the unsigned convolution.

    (a+b)^2/(a^2 b^2)=1/a^2+1/b^2+2/(ab), 1/(ab)=(1/a+1/b)/(a+b).
    """
    f,s=[],[]
    t1=t2=0
    for k in range(3*n+2):
        inv=pow(2*k+1,-1,mod)
        t1=(t1+inv)%mod
        t2=(t2+inv**2)%mod
        f.append((-1)**k*inv**2%mod)
        z=pow(2*k+2,-1,mod)
        s.append((-1)**k*(2*z**2*t2+4*z**3*t1)%mod)
    H = [[f[r-j] for j in range(n+1)] + [(s[r-j]-s[r-j-1])%mod for j in range(n)]
         for r in range(n+1,3*n+2)]
    h=s[n+1:3*n+2]
    L=[[-sum(f[:n-j+1])%mod for j in range(n+1)]+[-s[n-j]%mod for j in range(n)],
       [1]*(n+1)+[0]*n]
    return H,h,L


def vcap(x, p, cap):
    if x == 0:
        return cap
    v=0
    while v<cap and x%p==0:
        v+=1
        x//=p
    return v


def split_test(H,h,L,p,cap):
    """Use unit row/column operations through the last scalar over Z/p^cap."""
    mod=p**cap
    A=[row.copy() for row in H]
    b=h.copy()
    obs=[row.copy() for row in L]
    m=len(b)
    for k in range(m-1):
        idx=next(((i,j) for i in range(k,m) for j in range(k,m) if A[i][j]%p),None)
        if idx is None:
            raise ArithmeticError("not a corank-one case")
        i,j=idx
        A[k],A[i],b[k],b[i]=A[i],A[k],b[i],b[k]
        for row in A+obs:
            row[k],row[j]=row[j],row[k]
        inv=pow(A[k][k],-1,mod)
        for i in range(k+1,m):
            mul=A[i][k]*inv%mod
            for j in range(k,m):
                A[i][j]=(A[i][j]-mul*A[k][j])%mod
            b[i]=(b[i]-mul*b[k])%mod
        # Clear the pivot row by column operations, including the observations.
        for j in range(k+1,m):
            mul=A[k][j]*inv%mod
            for row in obs:
                row[j]=(row[j]-mul*row[k])%mod
            A[k][j]=0  # other entries of pivot column already vanish
    d=vcap(A[-1][-1],p,cap)
    if not 0<d<cap:
        raise ArithmeticError("last pivot unit or unresolved at this precision")
    u=vcap(b[-1],p,cap)
    v=min(vcap(row[-1],p,cap) for row in obs)
    return d,u,v,max(0,d-u-v)


def determinant(mat, modulus=None):
    """Plain field elimination, distinct from the fraction-free exact solver."""
    if modulus is None:
        reduce = Q
        inverse = lambda t: 1/t
    else:
        reduce = lambda t: t % modulus
        inverse = lambda t: pow(t, -1, modulus)
    a = [[reduce(x) for x in row] for row in mat]
    d = reduce(1)
    for j in range(len(a)):
        i = next((k for k in range(j, len(a)) if a[k][j]), None)
        if i is None:
            return reduce(0)
        if i != j:
            a[i], a[j] = a[j], a[i]
            d = -d
        d = reduce(d*a[j][j])
        inv = inverse(a[j][j])
        for i in range(j+1, len(a)):
            scale = reduce(a[i][j]*inv)
            if scale:
                for k in range(j+1, len(a)):
                    a[i][k] = reduce(a[i][k] - scale*a[j][k])
    return d


def adjacent_check(n, coeff, p=None):
    """Check the whole quadratic identity using three distinct evaluations."""
    if p is None:
        reduce = Q
        inv = lambda a: Q(1, a)
    else:
        reduce = lambda a: a % p
        inv = lambda a: pow(a, -1, p)
    u = [inv((2*k+1)**2) for k in range(3*n+2)]
    v = [reduce(sum(u[j]*u[i-j] for j in range(i+1))) for i in range(len(u))]
    # Signed row/column reversals do not affect the common sign being tested.
    H = [[u[k+1+j] for j in range(n+1)] +
         [v[k+1+j]+v[k+2+j] for j in range(n)] for k in range(2*n+1)]
    D = determinant(H, p)
    assert D != 0
    a,b,c = coeff
    possible = {1,-1}
    for X in (-1, 0, 1):
        M,N=[X],[X*X]
        for val, val2 in zip(u,v):
            M.append(reduce(val-M[-1]))
            N.append(reduce(val2-N[-1]))
        adj = [[s[1+k+j] for s in (M,N) for j in range(n+1)] for k in range(2*n+2)]
        d = determinant(adj,p)
        possible &= {sign for sign in (1,-1) if reduce(c*d-sign*D*(a+b*X+c*X*X))==0}
    assert len(possible)==1


def main():
    rows=[]
    for f in sorted(HERE.glob("certificate-*-*.jsonl")):
        rows += [json.loads(a) for a in f.read_text(encoding="utf-8").splitlines()]
    assert [a["n"] for a in rows] == list(range(1,25))
    pts=direct_enclosure()
    num=0
    for a in rows:
        n=a["n"]
        check_intervals(a, pts)
        adjacent_check(n, a["ascending"], 2_147_483_647)
        if n <= 6:
            adjacent_check(n, a["ascending"])
        for p in (1_000_000_007, 2_147_483_647):
            u=modular_projective(n,p)
            v=a["ascending"]
            assert any(u) and any(x%p for x in v)
            assert all((u[i]*v[j]-u[j]*v[i])%p==0 for i in range(3) for j in range(i))
        for p,d in a["good_border_primes_le_10000"]:
            assert p>6*n+3
            cap=d+1
            H,h,L=mod_inputs(n,p**cap)
            got,u,v,e=split_test(H,h,L,p,cap)
            assert d==got and e==vcap(a["ascending"][2],p,cap)
            num+=1
    # Intentional cancellations, not claims about additional Catalan indices.
    # Nontrivial unit change of basis is already present in the actual cases.
    p,d=11,4
    for u,v in ((0,0),(1,0),(0,2),(1,1),(3,2),(0,6),(6,0)):
        M=[[1,0],[0,p**d]]
        L=[[1,p**v],[0,0]]
        _,_,_,e=split_test(M,[1,p**u],L,p,d+1)
        exact=1+Q(p**u*p**v,p**d)
        assert e==vcap(exact.denominator,p,d+1)==max(0,d-u-v)
    print(f"PASS: 48 transformed-coordinate projective checks, 24 independent "
          f"interval checks, 72 modular and 18 rational adjacent-border evaluations, "
          f"{num} local Smith tests and 7 synthetic cancellation cases")


if __name__=="__main__":
    main()
